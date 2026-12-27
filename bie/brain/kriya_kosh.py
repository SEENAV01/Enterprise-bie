"""The kriya kosh: how a line's verb makes its thing move (part 6, step 2; Navin, 12 December 2026).

``kriya_kosh.json`` holds the families of the books' verbs (counted in the 94 files), each with its Hinglish words, its
English verbs, the manner the player plays (``how``) and the course principle behind it. ``family_of`` reads a scene
line and returns the family it says; ``manner_of`` the manner for its moving things. Code, not AI: the writer keeps
choosing a line's kriya, and its own words say how."""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

KOSH = Path(__file__).with_name("kriya_kosh.json")


def _english(lemma: str) -> str:
    """A verb and its forms: absorb, absorbs, absorbed, absorbing; release, releases, released, releasing."""
    stem = lemma[:-1] if lemma.endswith("e") else lemma
    if lemma.endswith("y") and len(lemma) > 3 and lemma[-2] not in "aeiou":
        return rf"{lemma[:-1]}(?:y|ies|ied|ying)"
    return rf"(?:{re.escape(lemma)}|{re.escape(stem)}(?:es|ed|ing|s))" if stem != lemma else \
        rf"{re.escape(lemma)}(?:s|es|ed|ing|{re.escape(lemma[-1])}ed|{re.escape(lemma[-1])}ing)?"


@lru_cache(maxsize=1)
def families() -> tuple:
    data = json.loads(KOSH.read_text(encoding="utf-8"))
    out = []
    for f in sorted(data["families"], key=lambda f: f["pehle"]):
        words = re.compile(f["hinglish"], re.I)
        verbs = re.compile(r"\b(?:" + "|".join(_english(v) for v in f["angrezi"]) + r")\b", re.I) if f["angrezi"] else None
        out.append((f, words, verbs))
    return tuple(out)


QUOTED = re.compile(r"'[^']{1,80}'|\"[^\"]{1,80}\"|‘[^’]{1,80}’|“[^”]{1,80}”")


def found(text: str, moving: bool = True) -> list:
    """Every family the text says, in the kosh's order: [(family, the words that said it)]. Words in quotes are words
    put on the screen ('ACTIVATION OF ELECTRONS', 'JAGAANA'), not what the thing does. ``moving``: only the families
    with a manner for moving things (the others are drawn by the kriya's own engines)."""
    text = QUOTED.sub(" ", str(text or ""))
    hits = []
    for f, words, verbs in families():
        if moving and not f.get("how"):
            continue
        m = words.search(text) or (verbs.search(text) if verbs else None)
        if m:
            hits.append((f, m.group(0)))
    return hits


# ---- a line that speaks of moving or changing (rule E8), in one place (Navin, 25 December 2026, 16:40: "itne basic kaam
# ... failna judna tutna dabna"; 17:10: "script ka english version ... film ki kriyayein physics agar hinglish words nhi
# pehchanta"). Physics 2.1's chhaya had 62 lines of "aana-jaana"; the word list missed 15 of them ("gayi", "behta",
# "chakkar lagati", "badal rahi", "dheemi hoti"). So a line speaks of moving when any of these says so: the chhaya's own
# kriya for it, the English of the line (every film has its english.json, whatever language it is dubbed into), a
# Hinglish verb in any of its forms (made here from its root by code, not written word by word), the kosh's own
# Hinglish words, or a word of motion itself ("motion", "velocity").
SAID = (r"ja(?:a|ata|ate|ati|ta|te|ti|yega|yenge|kar)|aa(?:ta|te|ti|ya|ye|kar|yega)|pahunch\w*|chal\w*|"
        r"daud\w*|bah\w*|ghoom\w*|laut\w*|nikal\w*|chhod\w*|chhoot\w*|utha\w*|tair\w*|fail\w*|phail\w*|gir\w*|"
        r"chadh\w*|utar\w*|ludhak\w*|ghus\w*|bhar\w*|khisak\w*|dhakel\w*|ghum\w*|mud\w*|badh\w*|ghat\w*|"
        r"ban(?:ta|te|ti|a|e|i|kar)|tut\w*|toot\w*|jud\w*|mil(?:ta|te|ti|kar)|de(?:ta|te|ti)|le(?:ta|te|ti)|"
        r"bhej\w*|guzar\w*|nikaal\w*|"         # sending, passing through, taking out (12.6a, g)
        r"bhaag\w*|(?:ja|aa)\s+(?:rah|chuk)\w*|sarak\w*|palat\w*|"   # running, going and coming (Physics 2.1d)
        r"move\w*|flow\w*|travel\w*|enter\w*|leav\w*|pass\w*|cross\w*|pump\w*|carr\w*|releas\w*")
MOVING_WORDS = re.compile(r"(?i)\b(?:" + SAID + r")\b")      # the words of rule E8 as they stood to 25 December 2026
# Hinglish roots of moving and changing; every form is made from the root: gir -> gira, giri, girte, girega, girkar,
# gir raha, gir chuka. The last four are roots whose a drops before an ending (badal -> badle, nikal -> nikli).
ROOTS = ("jaa ja chal bhaag bhag daud daur beh bah ghoom ghum laut gir chadh charh utar sarak khisak palat mud badal "
         "badh barh ghat phail fail jud jod toot tut tod khul khol bhar nikal nikaal ghus pahunch ludhak uchhal tair ud "
         "ur phenk phek dhakel kheench khinch chhoot chhod uth hil kaanp guzar takra pighal ubal sookh ghul dab daba "
         "sikud phool phisal sambhal badl nikl pighl uchhl phisl sambhl").split()
TAILS = (r"(?:a|aa|e|i|ee|o|ao|aao|iye|na|ne|ni|ta|te|ti|tin|tee|ega|egi|enge|engi|oge|unga|ungi|ein|en|kar|ke|ya|yi|"
         r"ye|yin|aya|ayi|aye|aate|aata|aati|aana|aane|aaya|aayi|aaye|aaenge|aayega|aayegi)?")
AFTER = r"(?:\s+(?:rah|chuk|gay|ja|jaa|di|de|le|li|pad|baith|lag)\w*)?"
IRREGULAR = r"gaya|gayi|gaye|gayin|gai|aaya|aayi|aaye|aayin|aai|aate|aata|aati|aaega|aayega|aayegi|aayenge"
CHANGE = (r"(?:tez|dheem\w*|dheer\w*|kam|zyada|jyada|chhot\w*|bad\w*|garam|thanda|ulta|seedh\w*|khaali|band|ikattha|"
          r"jama|alag)\s+(?:ho|kar)\w*(?:\s+(?:rah|ja|jaa|ga|chuk)\w*)?")
TURN = r"chakkar\s+laga\w*|paar\s+kar\w*|peeche\s+(?:chhod|reh)\w*|aage\s+nikal\w*"
MOTION = r"motion|gati|raftaar|reverse\w*|velocity|speed|acceleration|retardation|displacement|vistha\w*|chakkar|rotat\w*|revol\w*"
HINDI_MOVING = re.compile(r"(?i)\b(?:(?:" + "|".join(sorted(ROOTS, key=len, reverse=True)) + r")" + TAILS + AFTER +
                          r"|" + IRREGULAR + r"|" + CHANGE + r"|" + TURN + r"|" + MOTION + r")\b")
USEFUL = re.compile(r"(?i)\bkaam\s+a\w*\b")     # "kaam aayenge": of use, not coming
ENGLISH_MOVING = ("move go come run travel fall rise roll slide turn rotate spin flow spread reach leave return cross pass "
                  "enter exit approach accelerate slow speed change increase decrease grow shrink break split join combine "
                  "open close push pull drop climb descend overtake reverse revolve circle orbit shift carry bring take "
                  "throw float sink melt boil freeze dissolve expand contract fill empty swell burst release escape "
                  "chase pump bounce swing drift").split()
ENGLISH_VERBS = re.compile(r"(?i)\b(?:" + "|".join(_english(v) for v in ENGLISH_MOVING) +
                           r"|went|gone|came|ran|fell|rose|drove|flew|threw|broke|took|brought|sped|slid|swung|sank|"
                           r"motion|velocity|speed|acceleration|displacement)\b")
# the chhaya's kriya (bie/brain/sawaal_suchi.json) that move or change a thing
MOVING_KRIYA = frozenset(("aana-jaana", "le jaana", "judna", "tootna", "ghoomna", "khulna-band", "pakadna-chhodna",
                          "bharna-khaali", "failna", "roop badalna"))


def speaks_of_moving(roman: str, english: str = "", kriya: str = "") -> bool:
    """Whether a line speaks of moving or changing (rule E8): its chhaya kriya, its English, any form of a Hinglish verb
    of moving, the kosh's own Hinglish words, or the old word list. Words in quotes are screen words, not acts."""
    if str(kriya or "").strip() in MOVING_KRIYA:
        return True
    text = USEFUL.sub(" ", QUOTED.sub(" ", str(roman or "")))
    if MOVING_WORDS.search(text) or HINDI_MOVING.search(text):
        return True
    if english and ENGLISH_VERBS.search(USEFUL.sub(" ", QUOTED.sub(" ", str(english)))):
        return True
    return bool(found(text, moving=True))


def family_of(*texts) -> dict | None:
    """The first family (by ``pehle``) that the first text saying any family says: a line's dekhna first, then its
    badlaav and raasta, the narration last."""
    for text in texts:
        hits = found(text)
        if hits:
            f, said = hits[0]
            return dict(f, said=said)
    return None


def manner_of(row: dict, line_text: str = "") -> dict | None:
    """The manner for a scene line's moving things: {"how", "naam", "said"}, or None when its words say no family."""
    f = family_of(row.get("dekhna"), " ".join(str(row.get(k) or "") for k in ("badlaav", "raasta")), line_text)
    return {"how": f["how"], "naam": f["naam"], "said": f["said"]} if f else None


CLAUSE = re.compile(r"[;,:]|\s(?:aur|phir|fir|then|and|jabki)\s", re.I)


def for_things(row: dict, line_text: str, names: dict) -> tuple:
    """Each thing its own verb: the line's dekhna is cut into clauses, and a clause's family goes to the things it
    names ("roshni gire; electron chamak kar upar uchhle": the light falls, the electron leaps). A clause that names
    nothing speaks of the things the clause before it named (Hindi drops the subject: "ek H⁺ ... badhe aur parat ke
    kinare atak jaaye"; "woh tel se takra kar wapas phisle"); a thing named by several clauses takes the family first
    in the kosh's order (the bounce before the glow of its charge). ``names`` maps a thing to the words that name it.
    Returns ({thing: manner}, the manner for the line's other things, the things the dekhna names)."""
    said, named, last = {}, set(), set()
    loose = None
    for clause in CLAUSE.split(QUOTED.sub(" ", str(row.get("dekhna") or ""))):
        here = {thing for thing, words in names.items()
                if any(re.search(rf"(?<![\w⁺⁻]){re.escape(w)}(?![\w⁺⁻])", clause, re.I) for w in words)}
        named |= here
        subject = here or last
        if here:
            last = here
        hits = found(clause)
        if not hits:
            continue
        f, word = hits[0]
        m = {"how": f["how"], "naam": f["naam"], "said": word, "pehle": f["pehle"]}
        if not subject:
            loose = loose or m
        for thing in subject:
            if thing not in said or m["pehle"] < said[thing]["pehle"]:
                said[thing] = m
    rest = family_of(" ".join(str(row.get(k) or "") for k in ("badlaav", "raasta")), line_text)
    line = {"how": rest["how"], "naam": rest["naam"], "said": rest["said"]} if rest else loose
    return said, line, named


def bhaav_of(how: str) -> dict | None:
    """The feeling at a manner's turn ({"who", "face", "line", "rank", ...}), or None (part 6, step 3)."""
    for f, _, _ in families():
        if f.get("how") == how and f.get("bhaav"):
            return dict(f["bhaav"], naam=f["naam"])
    return None


def hows() -> list:
    return [f["how"] for f, _, _ in families() if f.get("how")]
