"""What an annotated claim states, slot by slot, so the recall scorer credits a reader's record only when both state the
same proposition (Astra, 18 December 2026: "do not trust a correct noun alone"; compare ordered endpoints, the named
agent, polarity and negation, comparison direction and measured quantity, charge sign, and a number, factor or value with
its unit; 2 and 2.0 alike).

    proposition(claim)    the claim's proposition: its optional structured "target", else read from its words
    of_record(record)     a reader record (gyaan.read) in the same slots
    agree(rec, claim)     True: one proposition; False: a slot disagrees (a different proposition); None: unresolved, a
                          slot one side states cannot be read on the other. Unresolved is never credited.
    supported(prop)       whether the reader has a frame for this predicate, object and unit (defined here, before any
                          held-out testing): the relation an annotator labels is a candidate, not a supported claim

The reading here shares only the reader's names (gyaan.NAMES and its compartments, process names, number words and the
labels of its counts) and none of its patterns, so a fault in the reader's grammar is not repeated on the scorer's side.
It reads general cues (from … to, arrows, through / via / by, than, comparatives, negation, numbers with units, factor of /
-fold / times, per, precedes / after), never particular sentences.
"""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import gyaan  # noqa: E402

# the slots of each relation's proposition: core (both sides must state them) and optional (compared when the claim
# states one; a record that states more than the claim still matches, a claim that states more than the record is open)
SLOTS = {
    "move": (("thing", "frm", "to"), ("agent", "along")),
    "compare": (("quantity", "place", "other", "direction"), ()),
    "charge": (("thing", "value"), ()),
    "log": (("units", "factor"), ("sign", "h_change")),
    "order": (("sequence",), ()),
    "site": (("process", "place"), ()),
    "count": (("value", "counted", "per"), ()),
    "partition": (("quantity", "direction"), ()),
}
EXTRA_NAMES = {"stroma": [r"stromal"], "lumen": [r"lum[e]?nal"], "cytoplasm": [r"cytoplasm\w*", r"cytosol\w*"],
               "mitochondria": [r"mitochondri\w*"], "chloroplast": [r"chloroplasts"], "pump": [r"pumps?"]}
SAME_ID = {"proton": "h_plus"}
PLACES = set(gyaan.COMPARTMENT.values())
SPECIES = {"h_plus", "electron"}
NOT_AGENT = PLACES | SPECIES | {"ph", "mitochondria", "chloroplast", "thylakoid_membrane", "chloroplast_envelope",
                                "outer_mito_membrane", "lipid_layer", "neutral_h"}
PUMPS = {"pq", "b6f", "ets", "pump"}                       # what the reader's records call "pump"
# a count's object: what is counted, and per what. One NADP⁺ is reduced to one NADPH, so "per NADP⁺" and "per NADPH"
# count the same reduction.
SAME_PER = {"nadp": "nadph"}
READER_COUNTS = ("mitochondrial membranes", "electrons per NADPH")      # the labels gyaan.read gives its counts
NEG = re.compile(r"(?i)\b(?:not|never|cannot|neither|nor|nahi|nahin)\b|n't\b")
HINGLISH = re.compile(r"(?i)\b(?:hai|hain|ka|ki|ke|mein|se|ko|tak|hota|hoti|wala|wali)\b")
ENGLISH_NUMBERS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
                   "ten": 10, "twenty": 20, "hundred": 100, "thousand": 1000, "half": 0.5, "one half": 0.5, "½": 0.5}
UNIT = r"(nm|nanomet(?:er|re)s?|µm|um|mm|cm|km|mg|kg|ml|mmol|mol|kj|kcal|mv|°c|%|min|minutes?|sec|seconds?|hours?)"
UP = r"(?:higher|more|greater|larger|bigger|richer|increase[sd]?|rises?|raised|zyada|jyada|adhik|badh\w*|ooncha|oonchi)"
DOWN = r"(?:lower|less|fewer|smaller|poorer|decrease[sd]?|drops?|falls?|kam|ghat\w*|neecha|neechi)"
AMOUNT = r"(?:concentrations?|amounts?|numbers?|counts?|ions?|levels?|content|is|are|than|in|on|at|of|ka|ki|ke|mein|se|hai|hain)"


# ---- reading ---------------------------------------------------------------------------------------------------------
def _spans(text: str) -> list:
    """Every name in order: (start, end, id); the longest name wins where names overlap."""
    found = []
    for eid, pats in list(gyaan.NAMES.items()) + list(EXTRA_NAMES.items()):
        for p in pats:
            for m in re.finditer(r"(?<![\w⁺])(?:" + p + r")(?![\w])", text, re.I):
                found.append((m.start(), -m.end(), SAME_ID.get(eid, eid)))
    found.sort()
    out, last = [], -1
    for s, e, eid in found:
        if s >= last:
            out.append((s, -e, eid))
            last = -e
    return out


def _after(text: str, spans: list, pos: int, words: int = 2, keep=lambda e: True):
    """The first name that starts within a few words after pos."""
    for s, e, eid in spans:
        if s >= pos and keep(eid) and len(re.findall(r"\S+", text[pos:s])) <= words:
            return eid
    return None


def _before(spans: list, pos: int, keep=lambda e: True):
    """The last name that ends before pos."""
    got = [eid for s, e, eid in spans if e <= pos and keep(eid)]
    return got[-1] if got else None


def _numbers(text: str, spans: list) -> list:
    """(start, end, value) of the numbers in the text, outside names ("PS 2", "P700"); Hindi number words only in Hinglish."""
    words = dict(ENGLISH_NUMBERS)
    if HINGLISH.search(text):
        words.update(gyaan.NUMBER_WORDS)
    alt = "|".join(sorted((re.escape(w) for w in words), key=len, reverse=True))
    out = []
    for m in re.finditer(r"(?<![\w.])(\d+(?:\.\d+)?|" + alt + r")(?![\w])", text, re.I):
        if any(s <= m.start() < e for s, e, _ in spans) or re.match(r"\s+(?:not|nahi|n't)\b", text[m.end():], re.I):
            continue
        w = m.group(1).lower()
        out.append((m.start(), m.end(), float(w) if re.fullmatch(r"\d+(?:\.\d+)?", w) else float(words[w])))
    return out


def _lemma(word: str) -> str:
    w = word.lower()
    return w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w


STOP = (r"(?:is|are|was|were|be|been|can|could|will|would|may|must|has|have|had|does|do|did|in|of|on|at|by|to|from|"
        r"and|or|for|with|per|than|that|which|each|hai|hain|ka|ki|ke|ko|mein|se|tak|hota|hoti|hote|chahiye|lagte|lagta|"
        r"lagti|rehta|rehti|banta|banti)")


def _noun_at(text: str, spans: list, pos: int):
    """What the noun phrase at pos names: a name inside it, else its last word (singular)."""
    end, words = pos, []
    for m in re.finditer(r"\S+", text[pos:]):
        tok = m.group(0)
        core = tok.rstrip(".,;:!?)")
        if not core or re.fullmatch(r"(?i)" + STOP, core) or len(words) >= 4:
            break
        if not re.fullmatch(r"(?i)the|a|an", core):
            words.append(core)
        end = pos + m.start() + len(core)
        if core != tok:
            break
    named = [eid for s, e, eid in spans if pos <= s < end]
    if named:
        return named[0]
    return _lemma(words[-1]) if words and re.match(r"[A-Za-z]", words[-1]) else None


def _move(text: str, spans: list) -> dict:
    thing = next((eid for _, _, eid in spans if eid in SPECIES), None)
    ends = lambda eid: eid not in SPECIES
    frm = to = None
    m = re.search(r"(?i)\b(?:from|out\s+of)\s+(?:the\s+|a\s+|an\s+)?", text)
    if m:
        frm = _after(text, spans, m.end(), keep=ends)
    for m in re.finditer(r"(?i)\b(?:to|into|towards?|onto|reach(?:es)?)\s+(?:the\s+|a\s+|an\s+)?", text):
        if frm is None or re.search(r"(?i)\b(?:from|out\s+of)\b", text[:m.start()]):
            to = _after(text, spans, m.end(), keep=ends)
            if to:
                break
    if frm is None and to is None:
        m = re.search(r"→|->", text)
        if m:
            frm, to = _before(spans, m.start(), ends), _after(text, spans, m.end(), keep=ends)
    if frm is None and to is None:                         # Hinglish: "A se B tak / mein / ki taraf"
        for s, e, eid in spans:
            if eid in PLACES and re.match(r"\s+se\b", text[e:]):
                for s2, e2, eid2 in spans:
                    if s2 > e and eid2 in PLACES and re.match(r"\s+(?:tak|mein|me|ki\s+taraf|ke\s+andar)\b", text[e2:]):
                        frm, to = eid, eid2
                        break
                break
    agent = None
    is_agent = lambda eid: eid not in NOT_AGENT
    m = re.search(r"(?i)\b(?:through|via|by\s+way\s+of|by|using)\s+(?:the\s+|a\s+|an\s+)?", text)
    if m:
        agent = _after(text, spans, m.end(), keep=is_agent)
    if agent is None:
        for s, e, eid in spans:
            if is_agent(eid) and re.match(r"(?i)\s+(?:se\s+hokar|ke\s+zariye|ke\s+raaste|(?:ke\s+)?dwara|se)\b|"
                                          r"\s+(?:\w+\s+)?(?:moves?|carr(?:y|ies)|pumps?|transports?|lets?|allows?|"
                                          r"brings?|sends?|pass(?:es)?|transfers?|shuttles?)\b", text[e:]):
                agent = eid
                break
    along = (+1 if re.search(r"(?i)\b(?:down|along)\s+(?:the|its|this|their)?\s*(?:\w+\s+)?gradient|dhalaan\s+ke\s+"
                             r"(?:saath|sath|anusaar)", text) else
             -1 if re.search(r"(?i)\b(?:against|up)\s+(?:the|its|this|their)?\s*(?:\w+\s+)?gradient|dhalaan\s+ke\s+"
                             r"(?:ulat|viruddh|khilaaf)", text) else None)
    return {"thing": thing, "frm": frm, "to": to, "agent": _agent_class(agent), "along": along}


def _agent_class(eid):
    if eid is None:
        return None
    return "pump" if eid in PUMPS else eid


def _quantity_at(text: str, s: int, e: int, eid: str):
    if eid == "ph":
        return "ph"
    m = re.match(r"\s*([^\s.,;]+)", text[e:])
    if not m or re.fullmatch(r"(?i)" + AMOUNT + "|" + UP + "|" + DOWN + r"|differs?|changes?", m.group(1)):
        return "h_plus"                                    # "H⁺ concentration", "more H⁺ than", "H⁺ increases"
    return "other:" + _lemma(m.group(1))                   # "proton potential", "H⁺ gradient": another quantity


def _compare(text: str, spans: list) -> dict:
    m = re.search(r"(?i)\b(" + UP + "|" + DOWN + r")\b", text)
    if not m:
        return {"quantity": None, "place": None, "other": None, "direction": None}
    direction = +1 if re.fullmatch(r"(?i)" + UP, m.group(1)) else -1
    qs = [(s, e, eid) for s, e, eid in spans if eid == "ph" or eid == "h_plus"]
    right_after = [q for q in qs if q[0] >= m.end() and len(re.findall(r"\S+", text[m.end():q[0]])) <= 2]
    before = [q for q in qs if q[1] <= m.start()]
    q = right_after[0] if right_after else before[-1] if before else None
    quantity = _quantity_at(text, *q) if q else None
    place = other = None
    places = [(s, e, eid) for s, e, eid in spans if eid in PLACES]
    than = re.search(r"(?i)\bthan\b", text)
    if than:
        other = next((eid for s, e, eid in places if s >= than.end()), None)
        place = next((eid for s, e, eid in reversed(places) if e <= than.start() and eid != other), None)
    else:
        for s, e, eid in places:
            if re.match(r"(?i)\s+(?:se|ke\s+mukaable|ki\s+tulna\s+mein)\b", text[e:]):
                other = eid
                place = next((x for _, _, x in places if x != eid), None)
                break
    return _canonical_compare({"quantity": quantity, "place": place, "other": other, "direction": direction})


def _canonical_compare(p: dict) -> dict:
    """"A higher than B" and "B lower than A" are one comparison."""
    if p.get("place") and p.get("other") and p.get("direction") is not None and p["place"] > p["other"]:
        p = dict(p, place=p["other"], other=p["place"], direction=-p["direction"])
    return p


def _charge(text: str, spans: list) -> dict:
    m = re.search(r"(?i)\b(positive(?:ly)?|negative(?:ly)?|dhanaatmak|dhanatmak|rinaatmak|rinatmak)\b", text)
    if not m:
        return {"thing": None, "value": None}
    value = +1 if m.group(1).lower().startswith(("pos", "dhan")) else -1
    owner = re.search(r"(?i)\bcharge\s+(?:on|of)\s+(?:the\s+|a\s+|an\s+)?", text)
    thing = _after(text, spans, owner.end(), words=1) if owner else None
    if thing is None:
        thing = _before(spans, m.start(), lambda e: e in SPECIES) or _after(text, spans, m.end(), 6, lambda e: e in SPECIES)
    return {"thing": thing, "value": value}


def _log(text: str, spans: list) -> dict:
    units = factor = None
    power = re.search(r"10\s*\^\s*(\d+)|10([⁰¹²³⁴⁵⁶⁷⁸⁹]+)", text)          # 10^3, 10³: the factor, its digits no number
    if power:
        k = power.group(1) or power.group(2).translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789"))
        factor = float(10 ** int(k))
    nums = [n for n in _numbers(text, spans) if not (power and power.start() <= n[0] < power.end())]
    for s, e, v in nums:
        tail = text[e:]
        if re.match(r"(?i)\s*-?\s*(?:pH\s+)?(?:units?|ank|number)\b", tail):
            units = v
        elif factor is None and re.match(r"(?i)\s*-?\s*(?:fold|times|guna|x|×)(?![\w])", tail) or \
                re.search(r"(?i)(?:factor\s+of\s+(?:about\s+)?|×\s*)$", text[:s]):
            factor = v
        elif re.search(r"(?i)\bpH\s+(?:difference|change|drop|rise|fall)\s+of\s+$", text[:s]):
            units = v
    sign = (+1 if re.search(r"(?i)\bpH\b[^.;]{0,40}?\b(?:rises?|increases?|goes\s+up|badh\w*)", text) else
            -1 if re.search(r"(?i)\bpH\b[^.;]{0,40}?\b(?:falls?|drops?|decreases?|goes\s+down|gir\w*|ghat\w*)", text) else None)
    h = r"(?:H\s*⁺|H\s*\+|protons?|hydrogen\s+ions?)"
    h_change = (+1 if re.search(r"(?i)\b(?:more|zyada|adhik)\s+" + h, text) else
                -1 if re.search(r"(?i)\b(?:fewer|less|kam)\s+" + h, text) else None)
    return {"units": units, "factor": factor, "sign": sign, "h_change": h_change}


def _target(phrase: str, spans: list = None):
    """(counted, per) named by a count's object: "electrons per NADPH", "mitochondrial membranes"."""
    spans = _spans(phrase) if spans is None else spans
    per = re.search(r"(?i)\b(?:per|for\s+(?:each|every)|in\s+each|each)\s+", phrase)
    if per:
        counted = _before(spans, per.start()) or _lemma((re.findall(r"[A-Za-z][\w-]*", phrase[:per.start()]) or [""])[-1])
        after = _noun_at(phrase, spans, per.end())
        return counted or None, SAME_PER.get(after, after)
    words = re.findall(r"[A-Za-z][\w-]*", phrase)
    owner = spans[0][2] if spans else None
    return (_lemma(words[-1]) if words else None), SAME_PER.get(owner, owner)


def _count(text: str, spans: list) -> dict:
    nums = _numbers(text, spans)
    pick = nums[0] if len(nums) == 1 else next(                     # two numbers: only "is N" says which is the count
        (n for n in nums if re.search(r"(?i)\b(?:is|are|equals?|hai|hain)\s+$|=\s*$", text[:n[0]])), None)
    if pick is None:
        return {"value": None, "counted": None, "per": None, "unit": None}
    s, e, value = pick
    u = re.match(r"(?i)\s*" + UNIT + r"(?![\w⁺])", text[e:])
    unit = u.group(1).lower() if u else None
    number_of = re.search(r"(?i)\bnumber\s+of\s+", text)
    if number_of:
        counted = _noun_at(text, spans, number_of.end())
    else:
        counted = None if unit else _noun_at(text, spans, e)
    per = None
    p = re.search(r"(?i)\b(?:per|for\s+(?:each|every)|in\s+each|each)\s+", text)
    if p:
        per = _noun_at(text, spans, p.end())
    else:
        has = re.search(r"(?i)\b(?:has|have|needs?|requires?|contains?|uses?|takes?|ko|mein|ki)\b", text)
        if has and has.start() < s:
            per = _before(spans, has.start())
    return {"value": value, "counted": counted, "per": SAME_PER.get(per, per), "unit": unit}


def _place_word(word: str):
    w = word.lower()
    for stem, name in (("mitochondri", "mitochondria"), ("chloroplast", "chloroplast"), ("thylakoid", "thylakoid"),
                       ("ribosome", "ribosome"), ("cytosol", "cytoplasm"), ("stromal", "stroma"), ("grana", "grana"),
                       ("granum", "grana")):
        if w.startswith(stem):
            return name
    return w


def _site(text: str, spans: list) -> dict:
    procs = [(re.search(r"(?i)\b(?:" + proc + r")\b", text), name) for name, (proc, _, _) in gyaan.PROCESS_SITE.items()]
    procs = [(m, name) for m, name in procs if m]
    process = procs[0][1] if len(procs) == 1 else None
    at = procs[0][0].end() if len(procs) == 1 else 0
    places = r"(" + gyaan.PLACES_ANY + r"|grana|granum|stromal)"
    m = re.search(r"(?i)\b(?:in|inside|within|at|on)\s+(?:the\s+|a\s+|an\s+)?(?:\w+\s+)?" + places + r"\b", text[at:]) or \
        re.search(r"(?i)\b" + places + r"\s+(?:mein|me|main|ke\s+andar)\b", text[at:])
    return {"process": process, "place": _place_word(m.group(1)) if m else None}


def _partition(text: str, spans: list) -> dict:
    if not re.search(r"(?i)\bpH\b", text):
        return {"quantity": None, "direction": None}
    d = (0 if re.search(r"(?i)\b(?:same|unchanged|does\s+not\s+change|doesn't\s+change|remains?|stays?|utna\s+hi|"
                        r"jitna\s+hi|wahi|nahi\s+badl\w*)\b", text) else
         +1 if re.search(r"(?i)\bpH\b[^.;]{0,30}?\b" + UP + r"|\b(?:raise[sd]?|increase[sd]?|doubles?)\s+(?:\w+\s+)?pH\b",
                         text) else
         -1 if re.search(r"(?i)\bpH\b[^.;]{0,30}?\b" + DOWN + r"|\b(?:lowers?|decrease[sd]?|halves?)\s+(?:\w+\s+)?pH\b",
                         text) else None)
    return {"quantity": "ph", "direction": d}


FORWARD = re.compile(r"(?i)→|->|\b(?:then|to|precede[sd]?|before|leads?\s+to|followed\s+by|through|via|se|tak|phir|"
                     r"ke\s+baad|passes|gives?|transfers?|reduces?)\b")
REVERSE = re.compile(r"(?i)\b(?:after|follows?|preceded\s+by|(?:receives?|gets?|accepts?|takes?)\s+(?:\w+\s+)?from)\b")


def _order(text: str, spans: list) -> dict:
    road = [(s, e, eid) for s, e, eid in spans if eid in gyaan.CHAIN]
    if len(road) < 2:
        return {"sequence": None}
    seq = [road[0][2]]
    for (s1, e1, a), (s2, e2, b) in zip(road, road[1:]):
        between = text[e1:s2]
        if REVERSE.search(between):                       # "B after A", "B receives electrons from A"
            seq.insert(seq.index(a), b)
        elif FORWARD.search(between) or re.search(r"(?i)\b(?:from|after)\b", text[:s1]):
            seq.append(b)
        else:
            return {"sequence": None}
    return {"sequence": seq}


READERS = {"move": _move, "compare": _compare, "charge": _charge, "log": _log, "order": _order, "site": _site,
           "count": _count, "partition": _partition}


def _binary_charge(p: dict) -> dict:
    """A charge is plus or minus: "not positive" is negative."""
    if p.get("relation") == "charge" and p.get("negated") and p.get("value") in (1, -1):
        p = dict(p, value=-p["value"], negated=False)
    return p


def proposition(claim: dict) -> dict:
    """The claim's proposition: {"relation", slots…, "negated"}; slots that cannot be read are None."""
    rel = claim.get("relation")
    target = claim.get("target")
    if isinstance(target, dict):
        core, optional = SLOTS.get(rel, ((), ()))
        known = set(core) | set(optional) | {"negated", "unit"}
        p = {"relation": rel, **{k: v for k, v in target.items() if k in known}}
        p["negated"] = bool(p.get("negated"))
        if rel == "compare":
            p = _canonical_compare(p)
        return _binary_charge(p)
    text = str(claim.get("claim") or "")
    if rel not in READERS:
        return {"relation": rel, "negated": False}
    spans = _spans(text)
    p = {"relation": rel, **READERS[rel](text, spans)}
    p["negated"] = False if rel == "partition" else NEG.search(text) is not None
    return _binary_charge(p)


def of_record(record: dict) -> dict:
    """A reader record in the proposition's slots."""
    r = dict(record)
    rel = r.get("relation")
    p = {"relation": rel, "negated": bool(r.get("negated"))}
    if rel == "move":
        p.update(thing=SAME_ID.get(r.get("thing"), r.get("thing")), frm=r.get("frm"), to=r.get("to"),
                 agent=_agent_class(r.get("agent")), along=r.get("along"))
    elif rel == "compare":
        p.update(_canonical_compare({k: r.get(k) for k in ("quantity", "place", "other", "direction")}))
    elif rel == "charge":
        p.update(thing=SAME_ID.get(r.get("thing"), r.get("thing")), value=r.get("value"))
    elif rel == "log":
        p.update({k: r.get(k) for k in ("units", "factor", "sign", "h_change")})
    elif rel == "order":
        p.update(sequence=[r.get("frm"), r.get("to")] if r.get("frm") and r.get("to") else None)
    elif rel == "site":
        p.update(process=r.get("process"), place=_place_word(r["place"]) if r.get("place") else None)
    elif rel == "count":
        counted, per = _target(str(r.get("what") or ""))
        p.update(value=r.get("value"), counted=counted, per=per, unit=None)
    elif rel == "partition":
        p.update(quantity=r.get("quantity"), direction=r.get("direction"), negated=False)
    return _binary_charge(p)


def _same(slot: str, a, b) -> bool:
    if slot == "sequence":
        return False                                       # handled in agree
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-12)
    return a == b


def agree(record: dict, claim: dict):
    """True, False or None (unresolved) for a record and a claim, both as propositions."""
    rel = record.get("relation")
    if rel != claim.get("relation") or rel not in SLOTS:
        return False
    if bool(record.get("negated")) != bool(claim.get("negated")):
        return False
    if rel == "count" and (record.get("unit") or None) != (claim.get("unit") or None):
        return False                                       # a wavelength is not a count
    core, optional = SLOTS[rel]
    open_ = False
    for slot in core:
        a, b = record.get(slot), claim.get(slot)
        if a is None or b is None:
            open_ = True
        elif slot == "sequence":
            frm, to = a[0], a[-1]
            if frm not in b or to not in b or b.index(frm) >= b.index(to):
                return False
        elif not _same(slot, a, b):
            return False
    for slot in optional:
        a, b = record.get(slot), claim.get(slot)
        if b is None:
            continue
        if a is None:
            open_ = True
        elif not _same(slot, a, b):
            return False
    return None if open_ else True


COUNT_FRAMES = {_target(label) for label in READER_COUNTS}


def supported(p: dict) -> bool:
    """Whether the reader has a frame for this proposition's predicate, object and unit."""
    rel = p.get("relation")
    if rel not in SLOTS or any(p.get(s) is None for s in SLOTS[rel][0]):
        return False
    if rel == "move":
        return p["thing"] == "h_plus" and p["frm"] in PLACES and p["to"] in PLACES
    if rel == "compare":
        return p["quantity"] in ("ph", "h_plus") and p["place"] in PLACES and p["other"] in PLACES
    if rel == "charge":
        return p["thing"] in gyaan.FACTS["charge"]
    if rel == "order":
        return sum(x in gyaan.CHAIN for x in p["sequence"]) >= 2
    if rel == "site":
        return p["process"] in gyaan.PROCESS_SITE
    if rel == "count":
        return not p.get("unit") and (p["counted"], p["per"]) in COUNT_FRAMES
    if rel == "partition":
        return p["quantity"] == "ph"
    return rel == "log"
