"""The doubts of a heading's films, ready before a learner has them (``bie.shak/1``, 1 January 2027; NIYAM TG-225).

The tutor's first layer (``tutor``) answers from what the notes hold: every KYUN, every wrong thought. On film b of 11.10.4 that is seven questions for 41 lines, and half the things that can be touched have none. A learner who stops asks more kinds of things than why: what is that, where has it come from, where did it go,
what if it were not there, how is it other than the one before, where is that number from (Astra's Kaam 31 found ten kinds in two hundred real questions; two taps told them apart in most). Asked of an AI at the moment itself each costs money, takes seconds and is read by nobody before the child reads it.

So they are written once for a heading, by the same writer, when its form is written: on each line that says something new, as a student of that class would ask it, with a short answer. Code checks what code can see; then one who did not write them reads every answer by the textbooks (``kyun_gehra``'s reader), and only
what he calls exactly true is kept. At the film the answer is there at once and costs nothing. No subject is known here."""
from __future__ import annotations

import re

from . import kyun_gehra as kg
from .kitab_panna import tokens

SCHEMA = "bie.shak/1"
KISM = {"kya": "what is this, what is its work", "kahan_se": "where has it come from", "kahan_gaya": "where does it go, what becomes of it", "kyun": "why does it do that", "kyun_nahi": "why does it not do the other thing", "agar_na": "what if it were not there, or were more, or less",
        "farak": "how is it other than that one", "number": "where is this number from, what does it count", "shabd": "what does this word mean"}
SAWAAL, JAWAB = 14, 34                    # words of a doubt, and of its answer
BOLNA = 5                                 # a line of fewer words says nothing that could be asked about
KHAALI = 0.3                              # so many of the telling lines may stand without a doubt
WAHI = 0.7                                # two questions that share this much are one

TASK = """You are BIE's writer. A student of this class will watch the films of {title}, stop them, touch a thing and ask. Write {work}/shak.json: for each film below the doubts
he really has, each with its answer, so that the film answers him at once:
{{"schema": "bie.shak/1", "films": {{"<film>": [{{"n": 7, "cheez": "...", "kism": "...", "q": "...", "a": "...", "q_en": "...", "a_en": "...", "srot": "kitaab"}}]}}}}
- n: the line at which he stops. Every line that says or shows something new has one doubt, a hard one two or three; a greeting, a question of the teacher's or a line that only
  leads on has none. What the film has not told by then he does not know: do not ask as if he did.
- cheez: the thing he touches, a name from that film's list, spelt as there. Each thing of the list is asked about at least once.
- kism, one of: {kism}. All that fit are used over a film, not "kyun" alone.
- q: as he says it himself, at most {sawaal} words, simple and short, and it names the thing. Nothing that the line itself has just answered; none of the questions that are ready
  already (given with each film), and no question twice.
- a: at most {jawab} words. Its first sentence answers; what follows says by what. Exactly true: "sirf", "hamesha", "kabhi nahi" only where they are. Nothing without a mind wants or likes
  anything. It does not say that the film will tell it.
- srot: "kitaab" when the book's text below says it, otherwise the standard book and chapter that does. What you are not sure of you do not write: take another doubt.
q and a in the language of the lines (easy Hinglish, science words in English): the voice says them. q_en and a_en: the same two in plain English, for the screen: nothing more, nothing
less, the same numbers.

THE BOOK'S TEXT:
{book}

{films}

Reply DONE when the file is written."""

PHIR = """BIE's code read {work}/shak.json and found this. Correct those entries in the file, leave the others as they are, then reply DONE:
{problems}"""


def bolti(line: str) -> bool:
    """Whether a line says something that could be asked about: not a question, not a few words that lead on."""
    return len(str(line).split()) >= BOLNA and not str(line).strip().endswith("?")


def film_ka(film: str, lines: list, cheezein: list, ready: list) -> str:
    out = [f"FILM {film}", "things: " + ", ".join(cheezein), "ready already: " + (" | ".join(ready) or "(none)")]
    return "\n".join([*out, *(f"{n}. {t}" for n, t in enumerate(lines, 1))])


def poochho(films: dict, title: str, work, book: str) -> str:
    """``films``: {film: {"lines", "cheezein", "ready"}}."""
    return TASK.format(title=title, work=work, book=book or "(none)", kism="; ".join(f'"{k}" ({v})' for k, v in KISM.items()), sawaal=SAWAAL, jawab=JAWAB, films="\n\n".join(film_ka(f, x["lines"], x["cheezein"], x["ready"]) for f, x in films.items()))


def _wahi(a: str, b: str) -> bool:
    a, b = set(tokens(a)), set(tokens(b))
    return bool(a and b) and len(a & b) >= WAHI * len(a | b)


def parkho(got, films: dict, known: str, course: str = "") -> tuple:
    """({film: [the doubts nothing is wrong with]}, what is wrong with the others and what a film still lacks)."""
    said = (got or {}).get("films") if isinstance(got, dict) else None
    if not isinstance(said, dict):
        return {}, ['shak.json: {"schema": "bie.shak/1", "films": {"<film>": [{...}]}}']
    good, bad = {}, []
    for film, x in films.items():
        mine, lines, names = [], x["lines"], {str(c).lower(): c for c in x["cheezein"]}
        for i, e in enumerate(said.get(film) if isinstance(said.get(film), list) else [], 1):
            w = f"{film} {i}"
            if not isinstance(e, dict) or not isinstance(e.get("n"), int) or not 0 < e["n"] <= len(lines):
                bad.append(f"{w}: n is a line of the film, 1 to {len(lines)}")
                continue
            q, a = kg._sawaal(e.get("q")), str(e.get("a") or "").strip()
            why = kg._lambai(f"{w} q", q, SAWAAL) + kg._lambai(f"{w} a", a, JAWAB)
            if str(e.get("cheez") or "").strip().lower() not in names:
                why.append(f"{w}: cheez {e.get('cheez')!r} is not in the list: {', '.join(x['cheezein'])}")
            if e.get("kism") not in KISM:
                why.append(f"{w}: kism is one of {', '.join(KISM)}")
            if not q.endswith("?"):
                why.append(f"{w} q: {q[:80]!r} asks nothing")
            if any(_wahi(q, r) for r in x["ready"]) or any(_wahi(q, r["q"]) for r in mine):
                why.append(f"{w} q: {q[:80]!r} is there already: ask another thing")
            q_en, a_en = str(e.get("q_en") or "").strip(), str(e.get("a_en") or "").strip()
            why += kg._lambai(f"{w} q_en", q_en, SAWAAL + 6) + kg._lambai(f"{w} a_en", a_en, JAWAB + 12)
            if q_en and not q_en.endswith("?") or kg._ank(a) != kg._ank(a_en) or kg._ank(q) != kg._ank(q_en):
                why.append(f"{w} q_en, a_en: the same in English: a question stays a question, and the numbers stay the same")
            lost = sorted(kg._ank(a) - kg._ank(known) - {n for t in lines for n in kg._ank(t)} - kg._ank(q))
            srot = str(e.get("srot") or "").strip()
            if lost and srot.lower() in ("kitaab", "book", ""):
                why.append(f"{w} a: {', '.join(lost)} stands neither in the book's text nor in the lines: name its source in srot, or leave it out")
            if not srot or kg.apni_kitaab(srot, course):
                why.append(f"{w} srot: 'kitaab' when the text given says it, else the standard book and chapter that does")
            why += kg._shabd_ke(f"{w} a", a, q) if a else []
            bad += why
            if not why:
                mine.append({"n": e["n"], "cheez": names[str(e["cheez"]).strip().lower()], "kism": e["kism"], "q": q, "a": a, "q_en": q_en, "a_en": a_en, "srot": srot})
        good[film] = mine
        have, want = {m["n"] for m in mine}, [n for n, t in enumerate(lines, 1) if bolti(t)]
        left = [n for n in want if n not in have]
        if want and len(left) > KHAALI * len(want):
            bad.append(f"{film}: lines {', '.join(map(str, left[:20]))} have no doubt")
        bare = [c for c in x["cheezein"] if c not in {m["cheez"] for m in mine}]
        if bare:
            bad.append(f"{film}: nothing is asked about {', '.join(bare[:12])}")
    return good, bad


def cards(doubts: dict, films: dict) -> tuple:
    """(the cards a second reader judges, {id: entry}), as ``kyun_gehra`` shows a question with its answer."""
    rows, entries = [], {}
    for film, mine in doubts.items():
        for i, m in enumerate(mine, 1):
            rows.append({"id": f"{film}.s{i}", "film": film, "kism": "kyun", "n": m["n"], "line": films[film]["lines"][m["n"] - 1], "shart": ""})
            entries[f"{film}.s{i}"] = {"q": m["q"], "baat": m["a"]}
    return rows, entries


def pakke(doubts: dict, faisle: dict) -> tuple:
    """({film: the doubts whose answer the reader calls exactly true}, [what he says of the others])."""
    good, gone = {}, []
    for film, mine in doubts.items():
        good[film] = []
        for i, m in enumerate(mine, 1):
            v = faisle.get(f"{film}.s{i}") or {}
            if v.get("faisla") == "sahi":
                good[film].append({**m, **({"srot": v["srot"]} if v.get("srot") else {})})
            else:
                gone.append({"film": film, "n": m["n"], "q": m["q"], "a": m["a"], "faisla": v.get("faisla") or "unread", "kya": v.get("kya") or ""})
    return good, gone


def cheezein(tags: dict, lines: list) -> list:
    """What a learner can touch in a film, by the names of its form: what its lines hold and is a thing (no box of a board, no thought's cloud)."""
    abstract = {str(v.get("naam") or "") for v in tags.get("vastu_kosh") or [] if v.get("scale") == "abstract"}
    out = []
    for r in tags.get("lines") or []:
        for c in r.get("cheezein") or []:
            c = str(c).strip()
            if c and c not in abstract and c not in out and not re.search(r"(?i)\b(?:dabba|card|board|graph|table|label|meter|soch)\b", c):
                out.append(c)
    return out
