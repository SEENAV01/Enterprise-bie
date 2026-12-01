"""How BIE's Hindi voice says a Roman Hinglish line: in one go, every word in its own sound.

Navin, 30 November 2026, on BIE's film voice: "kayi vakyo ke ant mein ya shuru hone se pehale artificial si lagti hai use
pata ni lagta vakya ko bolna kaise hai kha jor vakya toota toota sa ho jata hai", and on the voice he chose: "clear crisp
voice and right and clear pronounciation of english and hindi words in my hinglish script, Indian accent ki hindi and
english pronounciation". Measured the same day on shot 13 of the 11.6.3 film (Claude's voice tests):

- the line was cut at every ";" and ":" and each piece said on its own, so the engine ended each piece as a sentence
  (the pitch fell at every cut; a listener program put five full stops into one line);
- the Hindi words stayed in Roman letters among Devanagari ones, so the phonemizer switched language inside the line
  (Hindi words read as English, the stress and flow broken);
- espeak writes ड़ as "r." (a full stop in the phonemes), so every दौड़, थोड़ा, बड़ा made the voice stop mid-line.

Here the whole line becomes one string of Kokoro phonemes: Hindi words through Devanagari (a word list for the words the
rules would read wrongly, then rules), English words as an Indian teacher says them (Devanagari from the word list, else
espeak's English phonemes moved to Indian sounds: retroflex t and d, a tapped r, w as v, th as an aspirated t), numbers
in Hindi words, and ड़ as the flap it is. Short forms and formulas are said before this, by ``studio_voice.spoken``.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

WORDS_FILE = Path(__file__).with_name("bolna_shabd.json")
_WORDS: dict | None = None


def words() -> dict:
    """{"hindi": {roman: devanagari}, "english": {word: devanagari}} from the rulebook (read once)."""
    global _WORDS
    if _WORDS is None:
        data = json.loads(WORDS_FILE.read_text(encoding="utf-8"))
        _WORDS = {"hindi": dict(data.get("hindi") or {}), "english": dict(data.get("english") or {})}
    return _WORDS


# --- Roman Hindi into Devanagari, for words the list does not hold -------------------------------------------------
VOWELS = (("aa", "आ", "ा"), ("ee", "ई", "ी"), ("ii", "ई", "ी"), ("oo", "ऊ", "ू"), ("uu", "ऊ", "ू"), ("ai", "ऐ", "ै"),
          ("au", "औ", "ौ"), ("a", "अ", ""), ("e", "ए", "े"), ("i", "इ", "ि"), ("o", "ओ", "ो"), ("u", "उ", "ु"))
CONSONANTS = (("chh", "छ"), ("kh", "ख"), ("gh", "घ"), ("ch", "च"), ("jh", "झ"), ("th", "थ"), ("dh", "ध"), ("ph", "फ"),
              ("bh", "भ"), ("sh", "श"), ("ng", "ङ्ग"), ("k", "क"), ("g", "ग"), ("c", "क"), ("j", "ज"), ("t", "त"),
              ("d", "द"), ("n", "न"), ("p", "प"), ("b", "ब"), ("m", "म"), ("y", "य"), ("r", "र"), ("l", "ल"), ("v", "व"),
              ("w", "व"), ("s", "स"), ("h", "ह"), ("z", "ज़"), ("f", "फ़"), ("q", "क़"), ("x", "क्स"))
ENDINGS = (("iyan", "ियाँ"), ("on", "ों"), ("ein", "ें"), ("ain", "ैं"))     # raaston, thailiyan, rakhein, hain
HALANT = "्"


def _rules(low: str) -> str:
    out, i, after_consonant = [], 0, False
    while i < len(low):
        for roman, full, sign in VOWELS:
            if low.startswith(roman, i):
                last = i + len(roman) == len(low)
                if last and after_consonant and roman in ("a", "i"):   # a final a or i is long: raasta, ungli
                    sign = "ा" if roman == "a" else "ी"
                out.append(sign if after_consonant else full)
                after_consonant, i = False, i + len(roman)
                break
        else:
            for roman, letter in CONSONANTS:
                if low.startswith(roman, i):
                    nxt = low[i + len(roman):i + len(roman) + 1]
                    if roman == "n" and out and not after_consonant and nxt and nxt not in "aeiouyh":
                        out.append("ं")                                   # n before a consonant: andar, ungli
                        i += 1
                        break
                    if after_consonant:
                        out.append(HALANT)
                    out.append(letter)
                    after_consonant, i = True, i + len(roman)
                    break
            else:
                out.append(low[i])
                after_consonant, i = False, i + 1
    return "".join(out)


def roman_hindi(word: str) -> str:
    """One Roman Hinglish word in Devanagari: "raaste" -> "रास्ते", "saalon" -> "सालों" (the list first, then rules)."""
    low = word.lower()
    known = words()["hindi"].get(low)
    if known:
        return known
    for end, sign in ENDINGS:
        if low.endswith(end) and len(low) > len(end) + 1:
            return _rules(low[:-len(end)]) + sign
    return _rules(low)


# --- numbers in Hindi words ----------------------------------------------------------------------------------------
ONES = ("शून्य एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस बाईस "
        "तेईस चौबीस पच्चीस छब्बीस सत्ताईस अट्ठाईस उनतीस तीस इकतीस बत्तीस तैंतीस चौंतीस पैंतीस छत्तीस सैंतीस अड़तीस उनतालीस "
        "चालीस इकतालीस बयालीस तैंतालीस चवालीस पैंतालीस छियालीस सैंतालीस अड़तालीस उनचास पचास इक्यावन बावन तिरपन चौवन पचपन "
        "छप्पन सत्तावन अट्ठावन उनसठ साठ इकसठ बासठ तिरसठ चौंसठ पैंसठ छियासठ सड़सठ अड़सठ उनहत्तर सत्तर इकहत्तर बहत्तर "
        "तिहत्तर चौहत्तर पचहत्तर छिहत्तर सतहत्तर अठहत्तर उन्यासी अस्सी इक्यासी बयासी तिरासी चौरासी पचासी छियासी सतासी "
        "अट्ठासी नवासी नब्बे इक्यानबे बानबे तिरानबे चौरानबे पंचानबे छियानबे सत्तानबे अट्ठानबे निन्यानबे").split()


def hindi_number(n: int) -> str:
    """361 -> "तीन सौ इकसठ"; a year 1100-1999 the way it is said: 1961 -> "उन्नीस सौ इकसठ"."""
    if n < 100:
        return ONES[n]
    if 1100 <= n <= 1999:
        return ONES[n // 100] + " सौ" + (" " + ONES[n % 100] if n % 100 else "")
    if n >= 10 ** 9:
        return " ".join(ONES[int(d)] for d in str(n))
    out = []
    for size, name in ((10 ** 7, "करोड़"), (10 ** 5, "लाख"), (1000, "हज़ार"), (100, "सौ")):
        if n >= size:
            out.append((hindi_number(n // size) if size > 100 else ONES[n // size]) + " " + name)
            n %= size
    if n:
        out.append(ONES[n])
    return " ".join(out)


def _numbers(text: str) -> str:
    def say(match):
        whole, part = match.group(1), match.group(2)
        said = hindi_number(int(whole))
        if part:
            said += " दशमलव " + " ".join(ONES[int(d)] for d in part)
        return said
    text = re.sub(r"(?<![\w.])(\d{1,12})(?:\.(\d+))?(?![\w])", say, text)
    return re.sub(r"\s*%", " प्रतिशत", text)


# --- English words with an Indian accent ---------------------------------------------------------------------------
SCIENCE = re.compile(r"(?:osis|otic|ase|ide|phyll|plast|tion|sion|ism|logy|metre|meter|ical|oid|ium|cyte|ose|ics)$")
SHORT_FORM = re.compile(r"(?<![A-Za-z0-9])([a-z])(\d+)([a-z])(?![A-Za-z0-9])")          # b6f -> b six f


def english_word(word: str, first: bool) -> bool:
    """A Roman word that is English, not Hindi: in the English list, or shaped like a science word, or a name (capital
    letter inside the line). Every other Roman word is read as Hindi."""
    low = word.lower()
    if low in words()["hindi"]:
        return False
    if low in words()["english"]:
        return True
    return (len(low) > 5 and SCIENCE.search(low) is not None) or (word[:1].isupper() and word[1:].islower() and not first)


INDIAN = (("ɾ", "ʈ"), ("ɹ", "ɾ"), ("ɚ", "əɾ"), ("ɝ", "əɾ"), ("ɜː", "əɾ"), ("tʃ", "c"), ("dʒ", "ɟ"), ("θ", "tʰ"), ("ð", "d"),
          ("w", "ʋ"), ("v", "ʋ"), ("æ", "ɛ"), ("eɪ", "eː"), ("oʊ", "oː"), ("ᵻ", "ɪ"), ("ɐ", "ə"))


def indian(phonemes: str, spelling: str) -> str:
    """espeak's American English phonemes the way an Indian teacher says them."""
    for american, indian_sound in INDIAN:
        phonemes = phonemes.replace(american, indian_sound)
    phonemes = re.sub(r"t(?!ʰ)", "ʈ", phonemes)
    phonemes = re.sub(r"d(?!ʰ)", "ɖ", phonemes)
    o = "ɔ" if "o" in spelling.lower() else "aː"                 # electron, not "electraan"
    return phonemes.replace("ɑː", o).replace("ɑ", o)


def hindi_phonemes(text: str, phonemize) -> str:
    """espeak's Hindi phonemes, and a doubled breathy stop said once held (गड्ढा: ɖɖʰ, not ɖʰɖʰ). ड़ and ढ़ stay as espeak
    writes them ("r.", "r.h"): Navin heard four ways on 1 December 2026 (espeak's own, a tap ɾ, a stop ɖ, the flap ɽ of
    30 November) and chose espeak's own; with ɽ the Hindi voice sounded "totli" (the voice was trained on espeak's
    spelling, so its own sign is the one it says best)."""
    said = phonemize(text, "hi")
    return re.sub(r"([bdɖɡkptʈcɟ])ʰ\1ʰ", r"\1\1ʰ", said)


WORD = re.compile(r"[A-Za-z]+(?:-[A-Za-z]+)*|[^A-Za-z]+")


def line_text(text: str, extra: dict | None = None) -> tuple:
    """(pieces, shown): the line as Devanagari runs and English words, ready to phonemize. ``extra`` is a chapter's own
    {word: devanagari} list (English or Hindi), checked before the rulebook. ``shown`` writes it out for a person."""
    extra = {k.lower(): v for k, v in (extra or {}).items()}
    text = SHORT_FORM.sub(lambda m: " ".join(_letter(c) for c in m.group(1)) + " " + " ".join(_digit(d) for d in m.group(2))
                          + " " + _letter(m.group(3)), text)
    text = _numbers(text)
    english = words()["english"]
    pieces, run, shown = [], [], []
    for match in WORD.finditer(text):
        token = match.group(0)
        if not token[:1].isascii() or not token[:1].isalpha():
            run.append(token)
            shown.append(token)
            continue
        first = not re.search(r"[^\W\d_]", text[:match.start()]) or bool(re.search(r"[.?!।]\s*$", text[:match.start()]))
        said = []
        for part in token.split("-"):
            low = part.lower()
            if low in extra:
                said.append(extra[low])
            elif low in english:
                said.append(english[low])
            elif english_word(part, first):
                said.append(None)
            else:
                said.append(roman_hindi(part))
        if None in said:                                         # an English word the lists do not hold
            if run:
                pieces.append(("hi", "".join(run)))
                run = []
            pieces.append(("en", token.replace("-", " ")))
            shown.append(f"[{token}]")
        else:
            dev = "-".join(said)
            run.append(dev)
            shown.append(dev)
    if run:
        pieces.append(("hi", "".join(run)))
    return pieces, "".join(shown)


def _letter(c: str) -> str:
    from bie.brain import studio_voice
    return studio_voice.LETTERS.get(c.upper(), c)


def _digit(d: str) -> str:
    from bie.brain import studio_voice
    return studio_voice.NUMBER_WORDS.get(d, d)


def phonemes(text: str, phonemize, extra: dict | None = None) -> str:
    """Kokoro phonemes for the whole line (``text`` as ``studio_voice.spoken`` left it); ``phonemize(text, lang)`` is the
    engine's own phonemizer."""
    pieces, _ = line_text(text, extra)
    said = []
    for lang, piece in pieces:
        if not piece.strip():
            continue
        if lang == "hi":
            said.append(hindi_phonemes(piece, phonemize))
        else:
            said.append(indian(phonemize(piece, "en-us"), piece))
    out = " ".join(p.strip() for p in said if p.strip())
    return re.sub(r"\s+([,.;:?!])", r"\1", out)
