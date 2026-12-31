"""One layer under every KYUN of the notes, and every answer read by a second reader (``bie.gehra/1``, 31 December 2026).

Navin's review of the notes of 11.6: "har KYUN ka jawab mechanism ki ek aur gehri layer khole. Answers scientifically precise hon." The page
had a reason under "Aisa kyun?", but not what was asked (it said "aisa" of a line that is not on the page), and the reason stopped where the
next "why" begins: "each carrier loses a little energy, so the electron has less in the end". Why does it lose it? Where does that go?

So each KYUN of a form becomes a card: the question in full (``q``), the answer (``baat``), and under it the question a sharp student asks on
hearing that answer (``aur.q``) with its answer one level down (``aur.a``): what acts on what, by which charge, bond, force, energy or number.
The writer writes them once for a heading, from the book's own text and the chapter's map (whose teacher's questions already go to a second
depth). What code can see it checks here: a second answer that says the first one again, a question that gives its answer away, a number that
stands nowhere, a word of two meanings, a scale read the wrong way (``paimana``), a molecule that "wants". What code cannot see, whether the
cause is the true cause, is asked of a reader who sits down fresh and has not seen the writer think: he reads every KYUN, every wrong thought's
answer and every box of the notes, and says of each whether it is exactly true. What he sends back is written once more. Where the two still differ
(the reader held the exact sentence in his hand and it was thrown away: 2 of 22, 31 December 2026) a teacher who sits down fresh writes it as he would sign it,
and one more reads that. What is still not "sahi" then is left out and named: an open question is better than a neat wrong one.

A wrong thought has one more line, ``lagta``: what makes it look true (1 January 2027). "Oxygen comes from CO₂" is half read off the equation, where CO₂ stands at the left and O₂ at the
right; a learner whose half truth is named first can let go of the other half, and one who only hears "wrong" cannot.

Nothing here knows a subject: a law, a molecule, a treaty and a map go through the same questions."""
from __future__ import annotations

import json
import re

from . import paimana, shabd
from .kitab_panna import tokens

SCHEMA = "bie.gehra/1"
SAWAAL, JAWAB, GEHRA, LAGTA = 18, 34, 48, 26       # words: a question, a first answer, a deeper one, what makes a wrong thought look true
NAYA, HISSA = 4, 0.4                    # so many telling words of the deeper answer, and this share of them, stand in nothing said before it
WAHI = 0.7                              # two questions that share this much are one question
CHAHAT = re.compile(r"(?i)\b(?:electrons?|protons?|atoms?|ions?|molecules?|enzymes?|cells?|paani|gas|gene|carbon|oxygen|nitrogen|hydrogen|ball|gaadi|charge)\b[^.;?!]{0,30}\b(?:chaht[aie]|chahte|chaahta|chaahti|khush|pasand)\b")
POOCH = re.compile(r"(?i)\b(?:kyun|kyon|kaise|kais[ai]|kya|kis|kis[ei]|kis(?:ne|ko|se|ka|ki|ke|mein|par)|kin|kin(?:ko|se|ka|ki|ke)|kaun|kaun(?:sa|si|se)|kitn[aie]|kahan|kahaan|kidhar|kab|why|how|what|which|who|where|when)\b")
FAISLA = ("sahi", "kachcha", "galat")


def naam(film: str, point, key: str, i: int) -> str:
    """A card's name in the files: the film, its teaching point, and which sentence of it."""
    return f"{film}.{str(point or '').rsplit('-', 1)[-1]}.{key}{i}"


def rows(films: dict, texts: dict) -> list:
    """Every sentence of the notes that states something, as a card: {"id", "film", "point", "kism": kyun | galat | notes, "line": the spoken line it belongs to, "shart", and its own words}."""
    out = []
    for film, t in (films or {}).items():
        said = texts.get(film) or []
        for b in t.get("baatein") or []:
            line = lambda n: str(said[n - 1]) if isinstance(n, int) and 0 < n <= len(said) else ""
            for kism, key in (("kyun", "k"), ("galat", "g"), ("notes", "n")):
                for i, x in enumerate(b.get(kism) or [], 1):
                    if isinstance(x, dict):
                        out.append({"id": naam(film, b.get("point"), key, i), "film": film, "point": b.get("point"), "kism": kism, "n": x.get("n"), "line": line(x.get("n")), "shart": b.get("shart") or "",
                                    **{k: str(x[k]) for k in ("baat", "soch", "lagta", "sach", "khaana", "kya") if x.get(k)}})
    return out


def apna(row: dict) -> str:
    """The words of a card that are held to be true."""
    return row.get("baat") or row.get("sach") or row.get("kya") or ""


TASK = """You are BIE's writer. The notes of {title} answer each KYUN once and stop where the next "why" begins. Write {work}/gehra.json, for
each of the {n} KYUN below{aur_galat}:
{{"schema": "bie.gehra/1", "kyun": {{"<id>": {{"q": ..., "baat": ..., "aur": {{"q": ..., "a": ..., "tal": ...}}, "srot": ...}}}}{galat_form}}}
- q: what is asked, in full: the reader does not see the line it belongs to. At most {sawaal} words, one question, and it does not give the
  answer away.
- baat: the answer below when it is exactly true as it stands; otherwise the same answer made exact. At most {jawab} words. The cause is the
  true cause, not a neat one.
- aur.q: what a sharp student asks on hearing THAT answer: why is that so, or how does it do it. Never the first question in other words.
- aur.a: one level down, at most {gehra} words: what acts on what, in order, and what that does. Name the thing that acts and what it acts by:
  a charge, a bond, a force, a shape, an energy, a count of particles; for a law, what it follows from; for a sum, why that operation; for
  history or society, who gained or lost what, and so did what. Nothing of it only says the first answer again. Where the first answer is
  already the bottom (a definition, a count, a law taken as given), go to how we know it, or to what would happen if it were not so. Never
  invent a mechanism: what you are not sure of is not written; take another true layer.
- tal: the level it goes down to, 2 to 6 words.
- srot: where aur.a stands. "kitaab" when the book's text below says it ("kitaab, <section>" when another section of the same book does);
  otherwise the standard book and chapter that does. The learner's own book is never named for what it does not say: a school book holds
  little of a second layer. A number that is neither in the book nor in the lines stands only where srot names its source.
{lagta}Exact: "sirf", "hamesha", "kabhi nahi", "poora", "turant", "har" only where they are true without exception. No molecule, electron or car wants
or likes anything. More and less say of what, against what, and which way (more negative, more positive).
Language as in the lines: easy Hinglish, science words in English (slope, bond, charge, pressure), nothing bookish, no English word a class
11 student would have to look up without its meaning beside it.
{paimane}
THE BOOK'S TEXT (what the learner's exam holds to; a word of the book stays the book's word):
{book}

THE TEACHER'S OWN QUESTIONS ON IT, some already a level down (raw material; check each before you use it):
{sawaal_list}

THE KYUN ({n}):
{rows}
{galat_rows}
Reply DONE when the file is written."""

LAGTA_KA = """- lagta (a wrong thought's, at most {lagta} words): what makes it look true to one who thinks it: the half of it that is right, or the sight, the word
  of the book or the everyday thing it comes from. It is exactly true itself and it is said with respect: a wrong thought is no foolishness.
  It does not say that the thought is wrong, and does not give the answer: that is the work of its "sach", which the learner reads after it.
"""

PHIR = """BIE's code read {work}/gehra.json and found this. Correct those entries in the file, leave the others as they are, then reply DONE:
{problems}"""

JAANCH = """You teach {title} at a university and read a school book's notes before they are printed. You did not write them, and you do not know
who did. For each of the {n} entries below judge every statement in it, by standard textbooks and not by how well it reads. Write
{work}/gehra-jaanch.json: {{"schema": "bie.gehra-jaanch/1", "faisle": {{"<id>": {{"faisla": "sahi" | "kachcha" | "galat", "kya": ..., "theek": ..., "srot": ...}}}}}}
- "sahi": every statement is exactly true as it stands, the cause given is the real cause, and the deeper answer (where there is one) really goes
  a level below the first. Nothing else is needed then.
- "kachcha": true in the main, but a word promises too much, a condition is missing, a comparison does not say which way, a term is used in a
  sense that another chapter contradicts without saying so, or the deeper answer only says the first again.
- "galat": a statement is false, or its cause is not the cause.
- The source under a deeper answer is judged apart from its statements: "kitaab" is the text below, and must say it; a named book must be one that
  does. If not, "srot" names the standard book and chapter that does, and "faisla" stays what the statements themselves deserve. Else leave "srot" out.
- "kya": which words, and what is true, in one or two sentences. "theek": the smallest change that makes it exactly true, in the entry's own
  language, no longer than it is now.
Ask of each: what is the weakest word in it? Would the cause still give the effect if it stood alone? In which case is it untrue? Of the reader's
own book: does it clash with the book's exam word without saying so? Do not praise, do not improve style, and do not hold back a "galat".
Write what you yourself would answer to the question first, in your head, before you read the answer.
A "soch" is a learner's wrong thought and is meant to be wrong; judge its "sach", and its "lagta" (what makes the thought look true: the fact named there must
itself be true, and must really lead a learner to that thought).
"holds when" is the condition the whole point stands under: judge the entry under it. If the condition itself is untrue, name it in "kya" as "holds when: ...", and
let the entry's faisla be its own.

THE BOOK'S TEXT:
{book}

THE ENTRIES ({n}):
{rows}

Reply DONE when the file is written."""

SUDHAAR = """A teacher of the subject read your notes of {title} without knowing who wrote them, and sent these back. For each: he may be right, and then
write it exactly true; or he may be wrong, and then keep it and say why in "jawab" (a fact and where it stands, not an opinion).
Write {work}/gehra-sudhaar.json: {{"schema": "bie.gehra-sudhaar/1", "sudhaar": {{"<id>": {{...the entry's fields that change, whole..., "jawab": ""}}}}}}
(a KYUN's fields: q, baat, aur {{q, a, tal}}, srot; a wrong thought's: sach, lagta; a box's: kya). The rules of length, language and exactness are the same.
{rows}

Reply DONE when the file is written."""


DASTAKHAT = """You teach {title} at a university. A writer and a teacher have gone over the entries below for a school book's notes and still differ on each. You
write each of them now, whole, as you would sign it: exactly true, and as easy to read as it is. Write {work}/gehra-dastakhat.json:
{{"schema": "bie.gehra-dastakhat/1", "likha": {{"<id>": {{...the entry's fields, whole...}}}}}}
(a KYUN's fields: q, baat, aur {{q, a, tal}}, srot; a wrong thought's: sach, and lagta, what makes it look true, at most {lagta} words; a box's: kya).
- What the teacher found is mended where he is right; where the writer's answer to him is right, that stands. Decide by standard textbooks, not by who said it.
- A question at most {sawaal} words, a first answer or a sentence at most {jawab}, a deeper answer at most {gehra}. When the whole truth is too long, say less, and say it
  exactly: leave a part out sooner than say it wrongly. The deeper answer stays one level below the first: what acts on what, and by what.
- The same language: easy Hinglish, science words in English, no English word a class 11 student would have to look up without its meaning beside it. Nothing
  without a mind wants or likes anything. srot: the standard book and chapter where the deeper answer stands, or "kitaab" when the text below says it.
- "holds when" is not yours to change here.

THE BOOK'S TEXT:
{book}

THE ENTRIES ({n}):
{rows}

Reply DONE when the file is written."""


def _dikhao(row: dict, entry: dict | None = None) -> str:
    e = entry or {}
    if row["kism"] == "galat":
        lagta = e.get("lagta") or row.get("lagta") or ""
        return f"[{row['id']}] soch: {row.get('soch', '')}" + (f"\n   lagta: {lagta}" if lagta else "") + f"\n   sach: {e.get('sach') or row.get('sach', '')}"
    if row["kism"] == "notes":
        return f"[{row['id']}] ({row.get('khaana', '')}) {e.get('kya') or row.get('kya', '')}" + (f"\n   holds when: {row['shart']}" if row["shart"] else "")
    if not e:
        return f"[{row['id']}] the line: {row['line'] or '(none)'}\n   the answer now: {row.get('baat', '')}" + (f"\n   holds when: {row['shart']}" if row["shart"] else "")
    aur = e.get("aur") or {}
    return f"[{row['id']}] {e.get('q', '')}\n   {e.get('baat', '')}" + (f"\n   > {aur.get('q', '')}\n   > {aur.get('a', '')}\n   source: {e.get('srot') or '(none)'}" if aur else "") + (f"\n   holds when: {row['shart']}" if row["shart"] else "")


def bina_lagta(cards: list) -> list:
    """The wrong thoughts of which nobody has said yet what makes them look true."""
    return [r for r in cards if r["kism"] == "galat" and not r.get("lagta")]


def lagta_jaanch(row: dict, text, sach: str = "") -> list:
    """What is wrong with one "lagta", by code."""
    w, text = f"{row['id']} lagta", str(text or "").strip()
    out = _lambai(w, text, LAGTA)
    if out:
        return out
    mine, truth = set(tokens(text)), set(tokens(sach or row.get("sach") or ""))
    if len(mine - set(tokens(row.get("soch") or ""))) < 2:
        out.append(f"{w}: it says the thought again; say what it comes from")
    if len(mine) > 2 and len(mine & truth) >= 0.6 * len(mine):
        out.append(f"{w}: it gives the answer away, which stands in 'sach'; say only what makes the thought look true")
    return out + _shabd_ke(w, text, row.get("soch") or "")


def poochho(cards: list, title: str, work, book: str, sawaal: list = ()) -> str:
    """What the writer is asked: the KYUN among the cards."""
    mine, bina = [r for r in cards if r["kism"] == "kyun"], bina_lagta(cards)
    scales = paimana.naam_liye(" ".join([book, *[r["line"] + " " + apna(r) for r in cards]]))
    return TASK.format(title=title, work=work, n=len(mine), sawaal=SAWAAL, jawab=JAWAB, gehra=GEHRA, book=book or "(none)", sawaal_list="\n".join(sawaal) or "(none)", rows="\n".join(_dikhao(r) for r in mine) or "(none)",
                       aur_galat=f", and for each of the {len(bina)} wrong thoughts after them" if bina else "", galat_form=', "galat": {"<id>": {"lagta": ...}}' if bina else "", lagta=LAGTA_KA.format(lagta=LAGTA) if bina else "",
                       galat_rows=f"\nTHE WRONG THOUGHTS ({len(bina)}):\n" + "\n".join(_dikhao(r) for r in bina) + "\n" if bina else "",
                       paimane="".join(f"Of {p['id']}: {p['sach']}.\n" for p in scales))


def _ank(text: str) -> set:
    return set(re.findall(r"\d+(?:[.,]\d+)*", str(text or "")))


def _lambai(where: str, text, most: int) -> list:
    n = len(str(text or "").split())
    return [f"{where}: nothing is written"] if not n else [f"{where}: {n} words, at most {most}"] if n > most else []


def _shabd_ke(where: str, text: str, near: str = "") -> list:
    """What code can see in one answer whatever it is about."""
    out = [f"{where}: {w['word']!r}: say {w['say']} (NIYAM S-21)" for w in shabd.words(text)]
    if CHAHAT.search(text):
        out.append(f"{where}: {CHAHAT.search(text).group(0)!r}: a thing without a mind wants nothing; say what acts on it")
    return out + [f"{where}: {f['says'][:70]!r}: {f['why']}" for f in paimana.check(text, near)]


def _sawaal(text) -> str:
    """A question with its mark: what asks and only lacks the mark is not sent back for it (31 December 2026: a KYUN of 11.6 was lost on that alone)."""
    t = str(text or "").strip()
    return re.sub(r"[\s.…!।]+$", "", t) + "?" if t and not t.endswith("?") and POOCH.search(t) else t


def saaf(e):
    """An entry as it is judged and kept."""
    if not isinstance(e, dict):
        return e
    aur = e.get("aur")
    return {**e, **({"q": _sawaal(e["q"])} if e.get("q") else {}), **({"aur": {**aur, "q": _sawaal(aur["q"])}} if isinstance(aur, dict) and aur.get("q") else {})}


def apni_kitaab(srot, course: str) -> bool:
    """True when a source names only the learner's own book and chapter: job bi8-c gave "NCERT Class 11 Biology, Ch 11" for aldolase, for amylose's helix and for the keto group of a six-carbon molecule, none of which stands there
    (31 December 2026). ``course`` is "<the book>, Chapter <n>: <its name>"."""
    word = lambda t: {w for w in re.findall(r"[a-z]{3,}|\d+", str(t or "").lower()) if w not in ("the", "and", "neet", "jee", "chapter", "for", "with")}
    book, _, chapter = str(course or "").partition(":")
    ank = re.search(r"(?i),?\s*\b(?:chapter|ch)\b\.?\s*(\d+)\s*$", book)
    book, chapter = word(book[:ank.start()] if ank else book), word(chapter)
    if len(book) < 3 or str(srot or "").strip().lower().startswith("kitaab"):
        return False

    def own(part: str) -> bool:
        n = re.search(r"(?i)\b(?:chapter|ch)\b\.?\s*(\d+)", part)
        return book <= word(part) and (bool(ank and n and n.group(1) == ank.group(1)) or bool(chapter) and len(chapter & word(part)) > len(chapter) / 2)
    parts = [x for x in str(srot or "").split(";") if x.strip()]
    return bool(parts) and all(own(x) for x in parts)


def ek_jaanch(row: dict, e, known: str, course: str = "") -> list:
    """What is wrong with one card's deeper layer, by code. ``known``: the book's text and the lines, for its numbers; ``course``: what is taught, with its book's name."""
    w = row["id"]
    if not isinstance(e, dict) or not isinstance(e.get("aur"), dict):
        return [f"{w}: each entry is {{q, baat, aur: {{q, a, tal}}, srot}}"]
    q, baat, aur = str(e.get("q") or ""), str(e.get("baat") or ""), e["aur"]
    q2, a2 = str(aur.get("q") or ""), str(aur.get("a") or "")
    out = _lambai(f"{w} q", q, SAWAAL) + _lambai(f"{w} baat", baat, JAWAB) + _lambai(f"{w} aur.q", q2, SAWAAL) + _lambai(f"{w} aur.a", a2, GEHRA)
    if out:
        return out
    for where, t in (("q", q), ("aur.q", q2)):
        if not t.rstrip().endswith("?") or not POOCH.search(t):
            out.append(f"{w} {where}: {t[:90]!r} asks nothing: a question holds a word that asks (kyun, kaise, kaun, kis, kitna ...) and ends in '?'")
    T = {k: set(tokens(t)) for k, t in (("q", q), ("baat", baat), ("q2", q2), ("a2", a2))}
    if len(T["q"] & T["q2"]) >= WAHI * max(1, len(T["q"] | T["q2"])):
        out.append(f"{w} aur.q: it is the first question again; ask why the ANSWER is so")
    new = T["a2"] - T["q"] - T["baat"] - set(tokens(row.get("line") or ""))
    if len(new) < NAYA or len(new) < HISSA * len(T["a2"]):
        out.append(f"{w} aur.a: it says the first answer again ({len(new)} new words that tell something): go one level down, to what acts and by what")
    if len(T["a2"] - T["q2"]) < NAYA:
        out.append(f"{w} aur.a: the question already holds the answer")
    if not str(e.get("srot") or "").strip():
        out.append(f"{w} srot: 'kitaab', or the standard book and chapter where the deeper answer stands")
    if apni_kitaab(e.get("srot"), course):
        out.append(f"{w} srot: {str(e['srot'])[:80]!r} is the learner's own book: 'kitaab' when the text given says aur.a, 'kitaab, <section>' when another section of it does, else the standard book and chapter that does")
    lost = sorted(_ank(a2 + " " + baat) - _ank(known) - _ank(row.get("line") or "") - _ank(row.get("baat") or ""))
    if lost and str(e.get("srot") or "").strip().lower() in ("kitaab", "book", ""):
        out.append(f"{w}: {', '.join(lost)} stands neither in the book's text nor in the lines: name its source in srot, or leave it out")
    near = " ".join((q, baat, q2, a2))
    return out + [p for where, t in (("baat", baat), ("aur.a", a2), ("q", q), ("aur.q", q2)) for p in _shabd_ke(f"{w} {where}", t, near)]


def parkho(got, cards: list, known: str, course: str = "") -> tuple:
    """({id: entry} that nothing is wrong with, what is wrong with the others)."""
    said = (got or {}).get("kyun") if isinstance(got, dict) else None
    if not isinstance(said, dict):
        return {}, ['gehra.json: {"schema": "bie.gehra/1", "kyun": {"<id>": {...}}}']
    good, bad = {}, []
    for r in cards:
        if r["kism"] != "kyun":
            continue
        e = saaf(said.get(r["id"]))
        why = ek_jaanch(r, e, known, course) if r["id"] in said else [f"{r['id']}: it is not in the file"]
        bad += why
        if not why:
            good[r["id"]] = {"q": e["q"].strip(), "baat": e["baat"].strip(), "aur": {k: str(e["aur"].get(k) or "").strip() for k in ("q", "a", "tal")}, "srot": str(e["srot"]).strip()}
    kahe = got.get("galat") if isinstance(got.get("galat"), dict) else {}
    for r in bina_lagta(cards):
        text = (kahe.get(r["id"]) or {}).get("lagta") if isinstance(kahe.get(r["id"]), dict) else None
        why = lagta_jaanch(r, text)
        bad += why
        if not why:
            good[r["id"]] = {"lagta": str(text).strip()}
    return good, bad


SIRF_SROT = re.compile(r"(?is)\s*(?:source|srot)\s*[:=]\s*(\S.*?)\s*")


def srot_lagao(entries: dict, faisle: dict, course: str = "") -> dict:
    """The entries with the source that the reader named in the place of one that does not say it. The learner's own book named whole is no better a source from him than from the writer."""
    return {i: {**e, "srot": faisle[i]["srot"]} if e and e.get("aur") and (faisle.get(i) or {}).get("srot") and not apni_kitaab(faisle[i]["srot"], course) else e for i, e in entries.items()}


def jaanch_poochho(cards: list, entries: dict, title: str, work, book: str) -> str:
    return JAANCH.format(title=title, work=work, n=len(cards), book=book or "(none)", rows="\n".join(_dikhao(r, entries.get(r["id"])) for r in cards))


def jaanch_parkho(got, cards: list) -> tuple:
    """({id: {"faisla", "kya", "theek"}}, what is missing in his reading)."""
    said, out, bad = (got or {}).get("faisle") if isinstance(got, dict) else None, {}, []
    for r in cards:
        v = (said or {}).get(r["id"]) if isinstance(said, dict) else None
        if not isinstance(v, dict) or v.get("faisla") not in FAISLA:
            bad.append(f"{r['id']}: a faisla, one of {', '.join(FAISLA)}")
        elif v["faisla"] != "sahi" and not str(v.get("kya") or "").strip():
            bad.append(f"{r['id']}: {v['faisla']}, and not which words nor what is true")
        else:
            out[r["id"]] = {k: str(v.get(k) or "").strip() for k in ("faisla", "kya", "theek")}
            only = SIRF_SROT.fullmatch(out[r["id"]]["theek"])      # all that he would change is where it stands: the statements are right (job bi10-a: "dono sahi hain, par source ...", and the main KYUN of 11.6 part c lost its layer for the third time)
            srot = str(v.get("srot") or (only.group(1) if only and v["faisla"] == "kachcha" else "")).strip()
            if only and v["faisla"] == "kachcha":
                out[r["id"]] |= {"faisla": "sahi", "theek": ""}
            if srot:
                out[r["id"]]["srot"] = srot
    return out, bad


def sudhaar_poochho(cards: list, entries: dict, faisle: dict, title: str, work) -> str:
    return SUDHAAR.format(title=title, work=work, rows="\n".join(f"{_dikhao(r, entries.get(r['id']))}\n   HE SAYS ({faisle[r['id']]['faisla']}): {faisle[r['id']]['kya']}" + (f" | {faisle[r['id']]['theek']}" if faisle[r["id"]]["theek"] else "") for r in cards))


def dastakhat_poochho(cards: list, entries: dict, faisle: dict, rakha: dict, title: str, work, book: str) -> str:
    """The last word on what the writer and the reader still differ on: a teacher who sits down fresh writes it as he would sign it."""
    said = lambda r: f"{_dikhao(r, entries.get(r['id']))}\n   THE TEACHER ({faisle[r['id']]['faisla']}): {faisle[r['id']]['kya']}" + (f" | {faisle[r['id']]['theek']}" if faisle[r["id"]]["theek"] else "") + (f"\n   THE WRITER: {rakha[r['id']]}" if rakha.get(r["id"]) else "")
    return DASTAKHAT.format(title=title, work=work, book=book or "(none)", n=len(cards), sawaal=SAWAAL, jawab=JAWAB, gehra=GEHRA, lagta=LAGTA, rows="\n".join(said(r) for r in cards))


def dastakhat_parkho(got, cards: list, entries: dict, known: str, course: str = "") -> tuple:
    """({id: the entry as he signs it}, what is wrong): held to what every entry is held to."""
    out, _rakha, bad = sudhaar_parkho({"sudhaar": got.get("likha")} if isinstance(got, dict) else None, cards, entries, known, course)
    return out, bad


def sudhaar_parkho(got, cards: list, entries: dict, known: str, course: str = "") -> tuple:
    """({id: the entry as it is now}, {id: why he keeps it}, what is wrong)."""
    said, out, rakha, bad = (got or {}).get("sudhaar") if isinstance(got, dict) else None, {}, {}, []
    for r in cards:
        v = (said or {}).get(r["id"]) if isinstance(said, dict) else None
        if not isinstance(v, dict):
            bad.append(f"{r['id']}: it is not in the file")
            continue
        if str(v.get("jawab") or "").strip():
            rakha[r["id"]] = str(v["jawab"]).strip()
        if r["kism"] == "kyun":
            was = entries.get(r["id"]) or {}
            e = saaf({**was, **{k: v[k] for k in ("q", "baat", "srot") if v.get(k)}, "aur": {**(was.get("aur") or {}), **(v.get("aur") if isinstance(v.get("aur"), dict) else {})}})
            why = ek_jaanch(r, e, known, course)
            out.update({} if why else {r["id"]: e})
        else:
            key = "sach" if r["kism"] == "galat" else "kya"
            text, lagta, was = str(v.get(key) or "").strip(), str(v.get("lagta") or "").strip() if key == "sach" else "", entries.get(r["id"]) or {}
            why = _lambai(f"{r['id']} {key}", text, JAWAB) + _shabd_ke(f"{r['id']} {key}", text, apna(r)) if text else []
            why += lagta_jaanch(r, lagta, text) if lagta else []
            naya = {**({key: text} if text and text != (was.get(key) or apna(r)) else {}), **({"lagta": lagta} if lagta and lagta != was.get("lagta") else {})}
            out.update({r["id"]: {**was, **naya}} if naya and not why else {})
        bad += why
    return out, rakha, bad


# ---- on the page ------------------------------------------------------------------------------------------------------------
def lagao(baatein: list, gehra: dict | None, film: str = "") -> list:
    """The teaching points of a film with what this step made of them: each KYUN with its question and its deeper layer, each corrected sentence in its place. Only where the
    sentence it was written for still stands: a form written anew takes nothing old."""
    if not gehra:
        return baatein
    out = []
    for b in baatein:
        b = dict(b)
        for kism, key, field in (("kyun", "k", "baat"), ("galat", "g", "sach"), ("notes", "n", "kya")):
            got = []
            for i, x in enumerate(b.get(kism) or [], 1):
                e = gehra.get(naam(film, b.get("point"), key, i)) if isinstance(x, dict) else None
                if e and e.get("pehle") == x.get(field):
                    x = {**x, field: e.get(field) or x[field], **({k: e[k] for k in ("q", "aur", "lagta") if e.get(k)})}
                got.append(x)
            if got:
                b[kism] = got
        out.append(b)
    return out


def rakho(cards: list, entries: dict, faisle: dict, chhoda: dict) -> dict:
    """What is kept of a heading: {id: {"pehle": the sentence it was made for, ...}}: the entries, without a deeper layer on which the reader and the writer still differ."""
    out = {}
    for r in cards:
        e = entries.get(r["id"])
        if e is None:
            continue
        e = dict(e)
        if r["id"] in chhoda:
            e = {k: v for k, v in e.items() if k not in ("aur", "lagta")}
        out[r["id"]] = {"pehle": apna(r), **e, "faisla": (faisle.get(r["id"]) or {}).get("faisla") or ""}
    return out


def abhi(cards: list, before: dict, course: str = "") -> dict:
    """Of an earlier run's, what still stands: the same sentence, and read by a second reader. A source that only names the learner's own book is taken off it: nobody looked there."""
    return {r["id"]: {**before[r["id"]], **({"srot": ""} if apni_kitaab(before[r["id"]].get("srot"), course) else {})} for r in cards if (before.get(r["id"]) or {}).get("pehle") == apna(r) and (before[r["id"]].get("faisla") or "") == "sahi" and (r["kism"] != "galat" or r.get("lagta") or before[r["id"]].get("lagta"))}


def dump(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False, indent=1)
