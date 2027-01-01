"""What a moment of the form asks to be seen (``dikhe``), piece by piece, held against what then stands on the screen.

Why (28 December 2026). Code called a line of 2.3 done when every moment of it had become *something*: a glow, a dot that came.
221 of 287 lines passed so. Looked at one by one, many of them did not show what they were asked for: "bhaag: 1 m s⁻¹ ÷ 1.5 m" was a
glow on a fraction that still said 0.5 m, "teen chhote graph ek kataar mein" was one graph, "column ke bagal neeche ki or teer"
was no arrow at all. Nothing read ``dikhe`` back. Here it is read into its asks, each of a kind code can check:

- a number with its unit, or after "=", ":", "ank": it stands somewhere, or it is written;
- how many of a kind: "chaar graph", "do alag tangent", "dono points";
- a kind of thing: an arrow, a triangle, a clock, a table;
- words to be written: what stands after "label:", "patti:", "naam:";
- what code has no way to show: a small picture in a corner, prints a moving thing leaves behind.

An ask that is not met is said with the moment's own word, and the line is not counted as done. The writer says it in the form's own
fields (``tak``, a thing of its own), or a maker draws it."""
from __future__ import annotations

import re

from . import kata_hissa, naap_aankh, seedhi, soch, vastu

GINTI = {"ek": 1, "do": 2, "dono": 2, "donon": 2, "teen": 3, "teeno": 3, "teenon": 3, "chaar": 4, "chaaro": 4, "chaaron": 4, "paanch": 5, "paanchon": 5}
KISM = {"graph": ("naap.graph",), "graphs": ("naap.graph",), "tangent": ("naap.jeeva",), "tangents": ("naap.jeeva",), "chord": ("naap.jeeva",), "teer": ("naap.teer",),
        "nishaan": ("naap.nishan", "naap.bindu", "naap.khadi"), "point": ("naap.bindu",), "points": ("naap.bindu",), "gola": ("naap.bindu",), "tikona": ("naap.tikona",),
        "triangle": ("naap.tikona", "naap.kshetra"), "ghadi": ("naap.ghadi", "naap.meter"), "ghadiyan": ("naap.ghadi",), "table": ("naap.talika",), "board": ("naap.board",),
        "dabba": ("naap.dabba", "naap.gola"), "dabbe": ("naap.dabba", "naap.gola"), "card": ("naap.board", "naap.dabba", "naap.talika"), "gaadi": ("naap.gaadi",), "gaadiyan": ("naap.gaadi",),
        "bhaag": ("naap.bhaag",), "rectangle": ("naap.kshetra",)}
KITNE = re.compile(rf"(?i)\b({'|'.join(GINTI)})\s+((?:[a-z-]+\s+){{0,3}}?)({'|'.join(KISM)})\b")
SAB_KA = re.compile(r"(?i)\b(?:teenon?|chaaron?|donon?)\b")
AKELA = re.compile(rf"(?i)\b({'|'.join(k for k in KISM if k not in ('nishaan', 'point', 'points', 'gola', 'graph', 'graphs', 'card', 'triangle', 'chord', 'bhaag'))})\b(?!\s+(?:ka|ki|ke)\b)")
NAHI = re.compile(r"(?i)\b(?:nahi|na|bina|bagair|mit\w*|hat\w*|gayab|gaya|jaisa|jaisi|jaise|khaali|taiyaar)\b")
JHALAK = re.compile(r"(?i)\bkone\s+m(?:ein|e)\b|\bjhalak\b|\bchhaap\w*\b|\bcamera\b|\binset\b")
RUKE = re.compile(r"(?i)(?:,|;|\baur\b)?\s*(?:chhoti\s+)?(?:ghadi\s*[;,]\s*)?\d+(?:\.\d+)?\s*s\s+(?:ka\s+)?ruk\w*")      # "chhoti ghadi; 3 s ruk": the learner's time to think
GINNE_KE = re.compile(r"(?i)^\s*(?:tukd|tik\b|baar\b|guna\b|jagah|row|column|pankti|khaan|card|graph|point|hiss|patti|line|nishaan|strip)")
LIKHO = re.compile(r"(?i)\b(?:label|point|patti|naam-?patti|naam|nishaan|shabd|neeche|upar|paas|par|mein|aage|khadi|leti|board|dabba|card|bhaag|table|lambaai|=)\s*:\s*([^;]+?)(?:\s*;.*)?$")
CHALE = re.compile(r"(?i)\b(?:chal\w*|hot[aie]|ho|badh\w*|ghat\w*|chamk\w*|ban\w*|aa\w+|jaa\w*|khisk\w*|ruk\w*|dikh\w*|bach\w*|hil(?:e|ein|ta|ti|te|kar)?)\b")
NUM = re.compile(r"(?<![\w.])[-−+]?\d+(?:\.\d+)?")


def ginti(seen: str) -> list:
    """[(how many, the kind's word, its cards)] a phrase asks for: "chaar chhote graph" is four graphs."""
    return [(GINTI[m.group(1).lower()], m.group(3).lower(), KISM[m.group(3).lower()]) for m in KITNE.finditer(seen) if m.group(1).lower() != "ek"]


def ank(seen: str) -> list:
    """The quantities a phrase wants seen: [(value, unit)]. A count ("10 tukde", "4 tik") is not one."""
    out = []
    for v, u in soch.ank(f"{seen} "):
        said = re.search(rf"(.*?)(?<![\d.]){re.escape(f'{float(abs(v)):g}')}(?![\d.])(.*)$", seen)
        if not u and said and (GINNE_KE.search(said.group(2)) or re.search(r"(?i)\b(?:kadam|row|step|graph|fig\.?|card|line)\s*$", said.group(1))):
            continue
        out.append((float(v), u))
    return out


def suchi(said: str, rest: str) -> str:
    """A label that is a list of units goes on after its comma: "SI units: m, s, m/s, m/s²" stood on the board as "SI units: m" (2.4 d line 19)."""
    for item in str(rest).split(",") if soch.ikai(said.split(":")[-1].strip()) else []:
        if not item.strip() or soch.ikai(item.strip()) is None:
            break
        said = f"{said}, {item.strip()}"
    return said


def likhe(seen: str) -> str:
    """The words a phrase wants written after a colon ("patti: v +, a +"); "" when what follows is something that happens."""
    big = re.search(r"(?i)\bbade\s+shabd\s*:\s*([^,;]+?)\s*(?:[,;]|$)", seen)
    if big:                                              # "bade shabd: STOPPING DISTANCE, patti par label d": the big words end at the comma
        return "" if CHALE.search(big.group(1)) else big.group(1).strip(" .'’‘“”\"")
    in_quotes = re.search(r":\s*[\"“‘']([^\"”’']{1,40})[\"”’'](?=\s*(?:[,;]|$))", seen)
    if in_quotes:
        return in_quotes.group(1).strip()
    m = LIKHO.search(seen)
    said = m.group(1).strip(" .'’‘“”\"") if m else ""
    if m and re.match(r"(?i)label", m.group(0)):
        said = suchi(*[q.strip() for q in (said.partition(",")[0], said.partition(",")[2])])                # "label: t = 0, gend rekha ke 0 par": the label, and then what else is seen
    return "" if not said or CHALE.search(said) and not said.endswith("?") else said      # "rukne tak doori?" asks; it is no thing that happens


def _bits(text: str) -> list:
    return [w.lower() for w in re.findall(r"[^\s,;:()=+×÷/·→]+", str(text)) if len(w) > 1 or not w.isascii() or w.isalnum()]


def _likha(world: dict, scales: bool = False) -> list:
    """Every text on the screen now, each thing's own; a scale's own numbers only when they are asked for."""
    out = []
    for naam, x in world.items():
        if float(x["maan"].get("dikhe", 1) or 0):
            for g in naap_aankh._marks(world, naam):
                if g["kind"] == "text" and float(g.get("op", 1)) > 0 and (scales or x["card"]["id"] not in ("naap.graph", "naap.rekha") or not re.fullmatch(r"[-−]?\d+(?:\.\d+)?", g["text"])):
                    out.append(g["text"])
    return out


def stands_(world: dict, cards: tuple) -> bool:
    return any(float(x["maan"].get("dikhe", 1) or 0) and x["card"]["id"] in cards for x in world.values())


def kami(p: dict, states: list, written: list) -> list:
    """What one moment asks for and the line never shows. ``states``: the world after each of the line's words."""
    seen, out = RUKE.sub(" ", str(p.get("dikhe") or "")), []
    if not seen or p.get("kriya") == "mitna":
        return out
    strobe = any(float(x["maan"].get("chhaap") or 0) and float(x["maan"].get("dikhe", 1) or 0) for w in states for x in w.values())      # "har second ek chhaap": its way with a mark after every equal time stands there
    corner = re.search(r"(?i)\bkone\s+(?:mein|me|ki|ka)\s+(?:\w+\s+)?(gaadi|ghadi|patti)\b", seen)
    at_corner = re.search(r"(?i)\bkone\s+(?:mein|me)\s+([^,;]+)", seen)      # "kone mein roshni ka meter laal": a thing of the list that stands there is not a picture nobody listed (11.10.1d, 29 December 2026)
    listed = bool(at_corner) and any(float(x["maan"].get("dikhe", 1) or 0) and (own := [q for q in re.findall(r"\w{4,}", str(k).lower())]) and all(q in at_corner.group(1).lower() for q in own) for w in states for k, x in w.items())
    if JHALAK.search(seen) and not (listed and not re.search(r"(?i)\b(?:jhalak|chhaap\w*|camera|inset)\b", seen)) and not (strobe and "chhaap" in JHALAK.search(seen).group(0).lower()) and not (corner and any(stands_(w, KISM.get(corner.group(1).lower(), ())) for w in states)):
        out.append(f"{JHALAK.search(seen).group(0)!r}: a small picture beside, or what a moving thing leaves behind, is not drawn by code: list it as a thing, or leave the line to a maker")
        return out
    stands = lambda w, cards: [k for k, x in w.items() if float(x["maan"].get("dikhe", 1) or 0) and x["card"]["id"] in cards]
    for many, word, cards in ginti(seen):
        have = max((len(stands(w, cards)) for w in states), default=0)
        ends = max((sum(1 for k in stands(w, ("naap.jeeva",)) for _ in "ab") for w in states), default=0) if "naap.bindu" in cards else 0      # a chord has its two dots
        if max(have, ends) < many and not NAHI.search(seen):
            out.append(f"{many} {word} are asked for and {have or 'none'} {'stand' if have != 1 else 'stands'} there: list each as a thing of its own")
    mine = states[-1].get(p.get("cheez")) or {"card": {}, "par": ""}
    for m in AKELA.finditer(seen):
        word = m.group(1).lower()
        if word in ("dabba", "dabbe", "card") and mine["card"].get("id") == "naap.board" and re.search(r"(?i)\b(?:dabba|dabbe)\b", seen):      # "dabba bane" of an equation: it is boxed by its light
            continue
        if word == "teer" and ("→" in seen or mine["card"].get("id") == "naap.graph" and re.search(r"(?i)\bax[ei]s\b|\b(?:khadi|letti|neeche\s+ki|baayein\s+ki)\s+line\b", seen)):      # the sign itself, or the head an axis has
            continue
        if not any(stands(w, KISM[word]) for w in states) and not NAHI.search(seen) and not any(word in w for _, w, _ in ginti(seen)):
            out.append(f"a {word} is asked for and none stands there: list it, with its card")
    texts = [t for w in states for t in _likha(w)] + written
    texts += [" ".join(str("⁰¹²³⁴⁵⁶⁷⁸⁹".index(c)) for c in t if c in "⁰¹²³⁴⁵⁶⁷⁸⁹") for t in texts]      # "t² ka chhota 2"
    there = [abs(float(v)) for w in states for v, _, _ in naap_aankh.khade(w)] + [abs(float(q.replace("−", "-").replace("+", ""))) for t in texts for q in NUM.findall(t)]
    ends = [q for w in states for k in stands(w, ("naap.vakra",)) for q in (w[k]["maan"]["se"], w[k]["maan"]["tak"])]
    ends += [q for w in states for k in stands(w, ("naap.vakra",)) if float(w[k]["maan"].get("r_tak") or 0) > float(w[k]["maan"].get("r_se") or 0) for q in (w[k]["maan"]["r_se"], w[k]["maan"]["r_tak"])]
    there += [abs(float(q)) for q in ends]               # a curve is drawn from one moment to another, and a part of it glows from one to another
    there += [abs(q) for w in states for k in stands(w, (kata_hissa.CARD,)) for one in kata_hissa.kone(w[k]["maan"]) for q in one]      # a cut piece goes from corner to corner
    there += [q for w in states for k in stands(w, (seedhi.QAD,)) for q in seedhi.kitna_guna(w[k]["maan"])]      # "200,000 times"
    for w in states:                                     # a bar and a change of place on their own scale: from one number of it to the other ("100 se 140 tak hara teer")
        for k in stands(w, ("naap.teer", "naap.patti")):
            m_, on_ = w[k]["maan"], w.get(w[k]["par"] or "") or {"card": {}, "maan": {}}
            if on_["card"].get("id") == "naap.rekha" and m_.get("ikai") and f"({m_['ikai']})" in str(on_["maan"].get("naam") or ""):
                a, long = float(m_.get("se_par", m_.get("shuru", 0)) or 0), float(m_.get("maan", m_.get("lambai", 0)) or 0)
                there += [abs(a), abs(a + long)]
    if re.search(r"(?i)\b(?:axis|corner|nishaan)\b", seen) or mine["card"].get("id") in ("naap.rekha", "naap.graph"):
        there += [abs(float(q.replace("−", "-"))) for w in states for t in _likha(w, True) for q in NUM.findall(t)]
    on = states[-1].get(mine["par"] or "") or {"card": {}}
    asked = re.sub(r"(?i)\bt\s*=\s*\d+(?:\.\d+)?\s*s\s+par\b", " ", seen) if on["card"].get("id") == "naap.rekha" else seen      # "t = 2.0 s par" of a thing on its road: it stands where it is then
    lost = [f"{v:g}{' ' + u if u else ''}" for v, u in ank(asked) if not any(abs(abs(v) - q) <= 1e-6 + 0.004 * abs(v) for q in there)]
    if lost and not (mine["card"].get("id") == "naap.meter" and not float(mine["maan"].get("ank", 1))):      # a needle between little and much writes no number
        out.append(f"{', '.join(lost)} is asked for and nothing stands there or is written: say it in tak")
    want = likhe(seen)
    if want and not lost:
        have = " ".join(texts).lower().replace("∣", "|")
        gone = [b for b in _bits(want) if b not in have]
        if len(gone) > 0.4 * len(_bits(want)):
            out.append(f"{want!r} is asked for and is written nowhere: say label: and the words")
    return out


def jaanch(spec: dict, got: dict, rows: list) -> dict:
    """{line: [what its moments asked for and the screen never showed]}, for one measuring world as its lines leave it.
    ``rows``: the soch's own lines, before code read them."""
    world, out = vastu.things(spec), {}
    for row in rows:
        n, states = int(row["n"]), []
        entries = got.get(str(n)) or []
        for i, e in enumerate(entries):
            if e.get("badlo") and e.get("maan"):
                vastu.change(world, e["badlo"], e["maan"])
            if i + 1 == len(entries) or entries[i + 1].get("shabd") != e.get("shabd"):
                states.append({k: dict(x, maan=dict(x["maan"])) for k, x in world.items()})
        states = states or [world]
        written = [str(e.get(k) or "") for e in entries for k in ("likho", "bada")]
        why = [f"{p.get('shabd')!r}: {w}" for p in row.get("pal") or [] for w in kami(p, states, written)]
        if why:
            out[n] = list(dict.fromkeys(why))
    return out
