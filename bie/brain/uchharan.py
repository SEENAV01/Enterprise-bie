"""A chapter's own way of saying its words, made and checked by BIE (voice step 2).

Navin, 30 November 2026: "right and clear pronounciation of english and hindi words in my hinglish script, Indian
accent"; and, on the list of spellings: "To kya jab bhi koi naya chapter ya nayi book daalunga uske har chapter se pehale
ek ghanta lagega is uchharan list aur uski jaanch mein". It should not: BIE makes the list itself.

1. ``terms``: the English and science words of the chapter's lines (Roman script) that BIE's word list
   (``bolna_shabd.json``) does not hold.
2. The maker writes, once per chapter, how an Indian teacher says each in a Hinglish class, in Devanagari, a best
   spelling and one other (``messages``, ``SCHEMA``; checked by ``parse``).
3. ``listen``: the voice says each word in a short carrier line and a listener program hears it; the spelling heard
   closer to the word is kept (the other when the best is heard wrong), and words heard wrong both ways are named for
   Navin's review page.
4. ``respell``: the films speak the maker's Devanagari ``voice`` field, where one word can come spelled several ways
   ("थायलाकॉइड", "थाइलेकॉइड"); each spelling that sounds like a listed word is written the chapter's way before the voice
   says it. ``words_for_voice`` gives the same list to the voice for Roman lines (``KokoroEngine.words``).

Nothing here needs a model of its own: the maker is BIE's maker, the listener is faster-whisper when the machine has it
(else the list is used unheard and the record says so).
"""
from __future__ import annotations

import difflib
import json
import re
import unicodedata

DEVANAGARI = re.compile("^[\u0900-\u0963\u0966-\u097F\u200c\u200d ]{1,30}$")
TOKEN = re.compile("[\u0900-\u0963\u0966-\u097F]+")     # Devanagari words, without the danda (।, ॥)
ROMAN = re.compile(r"[A-Za-z][A-Za-z-]*")
NEAR = 0.86          # a spelling in a voice line is the listed word when its sound key is at least this close
HEARD = 0.7          # a word is heard right when the listener's nearest word is at least this close
CARRIER = "इसे {word} कहते हैं।"

MAP = {'ा': 'a', 'ि': 'i', 'ी': 'i', 'ु': 'u', 'ू': 'u', 'े': 'e', 'ै': 'e', 'ो': 'o', 'ौ': 'o', 'ं': 'n', 'ँ': 'n', '्': '', '़': '',
       'ॉ': 'o', 'ृ': 'ri', 'अ': 'a', 'आ': 'a', 'इ': 'i', 'ई': 'i', 'उ': 'u', 'ऊ': 'u', 'ए': 'e', 'ऐ': 'e', 'ओ': 'o', 'औ': 'o',
       'ऑ': 'o', 'क': 'k', 'ख': 'k', 'ग': 'g', 'घ': 'g', 'च': 'c', 'छ': 'c', 'ज': 'j', 'झ': 'j', 'ञ': 'n', 'ट': 't', 'ठ': 't',
       'ड': 'd', 'ढ': 'd', 'ण': 'n', 'त': 't', 'थ': 't', 'द': 'd', 'ध': 'd', 'न': 'n', 'प': 'p', 'फ': 'f', 'ब': 'b', 'भ': 'b',
       'म': 'm', 'य': 'y', 'र': 'r', 'ल': 'l', 'व': 'v', 'श': 's', 'ष': 's', 'स': 's', 'ह': 'h'}

SCHEMA = {"type": "object", "additionalProperties": False, "required": ["words"], "properties": {"words": {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["word", "best", "other"],
                               "properties": {"word": {"type": "string"}, "best": {"type": "string"},
                                              "other": {"type": "string"}}}}}}

INSTRUCTIONS = """You are BIE's pronunciation writer for an Indian teacher's Hinglish voice-over ({course}).
For each English or science word below, write in Devanagari how a good Indian teacher says it aloud in class: Indian
accent, every syllable clear, the stress where Indian classrooms put it, the way NEET teachers on YouTube say it (for
example thylakoid "थायलाकॉइड", grana "ग्राना", gradient "ग्रेडिएंट", chloroplast "क्लोरोप्लास्ट"). best is your best
spelling; other is one different spelling a listener might hear more clearly (a vowel or a stress mark changed), never
the same as best. Devanagari letters only, no Roman letters, no explanation. Answer JSON: {{"words": [{{"word", "best",
"other"}}]}} with every word below exactly once.
Words: {words}"""


def key(text: str) -> str:
    """A rough sound key of a word in either script (the listener checks use the same one): consonants and plain vowels,
    aspiration and doubled letters folded."""
    w = unicodedata.normalize('NFD', str(text or "").lower())
    w = ''.join(MAP.get(c, c) for c in w)
    w = re.sub(r'[^a-z]', '', w)
    for a, b in (('ph', 'f'), ('ch', 'c'), ('sh', 's'), ('th', 't'), ('kh', 'k'), ('gh', 'g'), ('dh', 'd'), ('bh', 'b'),
                 ('w', 'v'), ('z', 'j'), ('q', 'k'), ('x', 'ks'), ('ck', 'k'), ('ee', 'i'), ('oo', 'u'), ('aa', 'a')):
        w = w.replace(a, b)
    return re.sub(r'(.)\1+', r'\1', w).replace('h', '').replace('y', 'i')


def _close(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, key(a), key(b)).ratio() if key(a) and key(b) else 0.0


def terms(lines: list) -> list:
    """The English and science words of these Roman lines that BIE's word list does not hold (first spelling kept)."""
    from bie.brain import bolna
    english, hindi = bolna.words()["english"], bolna.words()["hindi"]
    seen, out = set(), []
    for line in lines or []:
        line = str(line or "")
        for match in ROMAN.finditer(line):
            for part in match.group(0).split("-"):
                low = part.lower()
                if len(low) < 4 or part.isupper() or low in seen or low in english or low in hindi:
                    continue
                first = not re.search(r"[^\W\d_]", line[:match.start()]) or bool(re.search(r"[.?!।]\s*$", line[:match.start()]))
                if bolna.english_word(part, first):
                    seen.add(low)
                    out.append(part)
    return out


def messages(words: list, course: str = "") -> list:
    return [{"role": "system", "content": INSTRUCTIONS.format(course=course or "school", words=", ".join(words))},
            {"role": "user", "content": "Write the spellings now."}]


def parse(answer, words: list) -> dict:
    """{word: {"best", "other"}} for the asked words whose spellings are Devanagari only; others are left out."""
    if isinstance(answer, str):
        try:
            answer = json.loads(answer)
        except ValueError:
            return {}
    asked = {w.lower(): w for w in words}
    out = {}
    for row in (answer or {}).get("words") or []:
        word = asked.get(str(row.get("word") or "").strip().lower())
        best, other = str(row.get("best") or "").strip(), str(row.get("other") or "").strip()
        if not word or not DEVANAGARI.match(best):
            continue
        out[word] = {"best": best, "other": other if DEVANAGARI.match(other) and other != best else ""}
    return out


def listen(table: dict, say, hear) -> dict:
    """Each word said in a carrier line (``say(text)`` -> audio file path) and heard (``hear(path)`` -> text): the
    spelling heard closer to the word is chosen. Returns {word: {"use", "heard", "score", "right"}}."""
    out = {}
    for word, row in table.items():
        tried = []
        for spelling in [row.get("best"), row.get("other")]:
            if not spelling:
                continue
            heard = hear(say(CARRIER.format(word=spelling))) or ""
            score = max([_close(spelling, w) for w in TOKEN.findall(heard) + ROMAN.findall(heard)] or [0.0])
            tried.append((score, spelling, heard))
            if score >= HEARD and spelling == row.get("best"):
                break
        score, use, heard = max(tried) if tried else (0.0, row.get("best"), "")
        out[word] = {"use": use, "heard": heard, "score": round(score, 2), "right": score >= HEARD}
    return out


def chosen(table: dict, heard: dict | None = None) -> dict:
    """{word: devanagari}: the spelling the listener chose, else the maker's best."""
    return {w: ((heard or {}).get(w) or {}).get("use") or row.get("best") for w, row in table.items() if row.get("best")}


def words_for_voice(choice: dict) -> dict:
    """The list as the voice takes it for Roman lines (``KokoroEngine.words``): lower-case word -> Devanagari."""
    return {w.lower(): v for w, v in choice.items() if v}


SHORT_KEY = 5        # a word whose sound key is shorter than this is matched only exactly (अंदर "andr" is not Andre)


def _alike(kt: str, kw: str) -> float:
    """How alike a line's word and a listed spelling sound, by their keys, for ``respell``. A short word counts only when
    it sounds exactly like it, a word two sounds longer or shorter is another word (कॉन्फ़ॉर्मेशनल is not कॉन्फ़ॉर्मेशन), and
    a word of five or six sounds must be very close (Navin, 1 December 2026: every अंदर was said "aandre" and अँधेरे turned
    into the same name Andre of the chapter's list, 0.89 and 0.91 alike by the loose test)."""
    if not kt or not kw or abs(len(kt) - len(kw)) > 1:
        return 0.0
    if kt != kw and (kt.startswith(kw) or kw.startswith(kt)):     # the listed word with an ending added or cut off
        return 0.0
    if len(kt) < SHORT_KEY:
        return 1.0 if kt == kw else 0.0
    ratio = difflib.SequenceMatcher(None, kt, kw).ratio()
    return ratio if len(kt) > 6 or ratio >= 0.95 else 0.0


def _everyday() -> set:
    """The everyday Hindi words of BIE's word list, in Devanagari: never rewritten as a chapter's term."""
    try:
        from bie.brain import bolna
        return {str(v) for v in bolna.words()["hindi"].values()}
    except Exception:                    # the word list is missing: the short-word test still guards
        return set()


def respell(text: str, choice: dict) -> str:
    """The voice line with every Devanagari spelling that sounds like a listed word written the chapter's way."""
    if not choice:
        return text
    targets = [(word, use, key(word), key(use)) for word, use in choice.items() if use]
    everyday = _everyday()

    def fix(match):
        token = match.group(0)
        if len(token) < 4 or token in everyday:
            return token
        kt, best = key(token), None
        for word, use, kw, ku in targets:
            if token == use:
                return token
            score = max(_alike(kt, kw), _alike(kt, ku))
            if score >= NEAR and (best is None or score > best[0]):
                best = (score, use)
        return best[1] if best else token
    return TOKEN.sub(fix, text)
