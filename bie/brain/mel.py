"""A chapter against itself: its references, its Summary and its exercises (books half A, part 4; registers R8 and R9
of SAB.md 2d ii, and R5's references).

NCERT's 2023 cuts removed sections, figures and tables and renumbered chapters, but left some text pointing at what was
cut or at the old numbers: "From Table 9.1" in Physics chapter 8, "section 9.10" in a chapter of eight sections, a
Summary that still sums up the removed tissue section, an exercise asking for "diplontic" life cycles the chapter no
longer teaches. The khakas found these by reading; this module finds them by code, on any chapter, from the reading's
own rows. It calls no AI.

- ``references(rows)``: every "Table / Fig. / Figure / Eq. / Section / Example N.M" is checked against the chapter's own
  number and against what the chapter prints. A number of another chapter is reported (``reference``), unless the
  sentence names that chapter; a number of this chapter that the chapter never prints as a caption, an equation
  number, a heading or an example is reported too (``reference_missing``): the item was cut, or its caption is printed
  in a picture.
- ``orphans(rows)``: a technical word of the Summary (``summary_orphan``, R8) or of an exercise (``exercise_gap``, R9)
  that the chapter's body never uses. Everyday words are the ones the books use in two or more subjects
  (``aam_shabd.txt``).
- ``reaches(rows, number, book)`` (14 December 2026, the khakas' faults the code had missed): what a sentence says is
  elsewhere, checked where it points. "Unit 12" or "Chapter 8" against the book's own contents (``book_ref``: a number
  the book does not have, or a chapter about something else while another chapter is about what the sentence names;
  "the preceding chapter" whose text never names the sentence's topic); "we discuss damped and forced oscillations
  later in the chapter" when the chapter never comes back to them (``promise``); "Recall, in Section 13.1.1, we have
  mentioned that ... determinate" when that section never says it (``recall``); "five oceans" and then "these four
  large oceans" (``count``); "the underlined zeroes", a mark the reading and the voice lose (``format_lost``); one
  sentence printed twice (``repeated``); "From Eqs. (10.15) and (10.16) we have" right after a section's own
  equations (10.19) and (10.20), numbers left from before a renumbering (``eq_stale``). ``book`` is a book's contents
  as ``book_index`` makes it from the book's chapters' rows; ``book_of(code)`` gives the books BIE has read
  (``kitab_suchi.json.gz``).

A row is ``(page, kind, text)``, the shape of the reader's blocks (``bie.brain.pages``: ``heading``, ``text``,
``caption``, ``label``, ``table``, ``equation``, ``aside``, ``running``). ``check_rows`` gives findings shaped like the
number engine's, ``{"kind", "says", "start", "why", "page"}``, with ``start`` in the text of the rows joined by newlines
(running heads left out). ``rows_of_pages`` and ``rows_of_chapter`` make rows from the reader's pages and from a
chapter map.
"""
from __future__ import annotations

import gzip
import json
import re
import sys
from collections import Counter
from pathlib import Path

COMMON = Path(__file__).with_name("aam_shabd.txt")
SUCHI = Path(__file__).with_name("kitab_suchi.json.gz")

# a reference: "Table 9.1", "Fig. 8.9(a)", "Eq. (9.8)", "Eqs. (10.15)", "section 9.10", "Example 6.2"
REF = re.compile(r"\b(?P<what>Tables?|Figs?\.|Figures?|Eqs?\.|Equations?|Sections?|section|Examples?|Exercises?)\s*"
                 r"\[?\(?(?P<n>\d{1,2})\.(?P<m>\d{1,2})\)?")
CAPTION = re.compile(r"^(?P<what>Table|Fig\.|Figure)\s*(?P<n>\d{1,2})\.(?P<m>\d{1,2})\b", re.IGNORECASE)
HEADING = re.compile(r"^(?P<n>\d{1,2})\.(?P<m>\d{1,2})(?:\.\d+)?\s+[A-Z]")
# words before a mention that make it a reference, not the caption itself ("shown in Fig. 3.2", "(Table 9.1)")
REFERRING = re.compile(r"(?i)(?:\b(?:in|from|see|shown|given|of|using|and|with|by|to|use|under|also|vide|refer|as|the)\s*|"
                       r"[(\[])\s*$")
SUMMARY = re.compile(r"(?i)^\s*summary\s*$")
EXERCISES = re.compile(r"(?i)^\s*exercises?\s*$")
WORD = re.compile(r"[A-Za-z][a-z]{6,}")
TECHNICAL_END = re.compile(r"(?i)(?:ase|ism|ology|osis|ation|ine|ide|cyte|phyll|plast|genesis|tropic|meter|ics?|ous|um|"
                           r"ae|ia)$")
UNREADABLE = 25          # more orphans than this in one part: the page was not read well (a scan), so none are said
EVERYDAY_END = re.compile(r"(?i)(?:ly|ed|ing|ings|ful|ness|ment|ments|ers)$")
# an exercise's word counts only when it looks like a term of science (exercises tell stories: trolleys, cyclists)
TECHNICAL_PART = re.compile(r"(?i)sperm|spor|phyt|plast|cyte|zyg|derm|carp|phyll|morph|chrom|ploid|tropi|therm|hydr|"
                            r"electr|isom|ether|benz")
RUN_ON = re.compile(r"(?:the|and|of|was|by|is|to)")
PONDER = re.compile(r"(?i)^\s*points?\s+to\s+ponder\s*$")


def _kind(word: str) -> str:
    w = word.lower()
    for prefix, kind in (("tab", "table"), ("fig", "figure"), ("eq", "equation"), ("sec", "section"),
                         ("exa", "example")):
        if w.startswith(prefix):
            return kind
    return "exercise"


def _text(rows) -> tuple[str, list]:
    """The rows' text joined by newlines (running heads out) and each kept row's start in it."""
    parts, starts, at = [], [], 0
    for row in rows:
        if row[1] == "running":
            starts.append(None)
            continue
        starts.append(at)
        parts.append(row[2])
        at += len(row[2]) + 1
    return "\n".join(parts), starts


def own_number(rows) -> int | None:
    """The chapter's number: the most common first number of its captions, numbered headings and references."""
    votes: Counter = Counter()
    own: Counter = Counter()
    for _, kind, text in rows:
        m = CAPTION.match(text)
        if m:
            votes[int(m.group("n"))] += 1
            own[int(m.group("n"))] += 1
        m = HEADING.match(text)
        if m and kind == "heading":
            votes[int(m.group("n"))] += 1
            own[int(m.group("n"))] += 1
        for m in REF.finditer(text):
            votes[int(m.group("n"))] += 0.25
    if not votes:
        return None
    best = votes.most_common(1)[0][0]
    return best if own[best] >= 2 else None    # a book's front pages list many chapters' figures, and are no chapter


def printed(rows, what: str, n: int, m: int) -> bool:
    """Whether the chapter prints item N.M of this kind itself (a caption, an equation's number, a heading, an
    example's title), not only a mention of it."""
    label = f"{n}.{m}"
    if what in ("figure", "table"):
        word = r"(?:Fig\.?|Figure)" if what == "figure" else r"Table"
        rx = re.compile(word + rf"\s*{n}\.\s?{m}(?!\d)", re.IGNORECASE)     # "Figure 9. 9 : Extra tropical cyclones"
        for _, kind, text in rows:
            for x in rx.finditer(text):
                if kind in ("caption", "label", "table") or x.start() == 0:
                    return True
                if not text[x.end():].strip() and not REFERRING.search(text[max(0, x.start() - 14):x.start()]):
                    return True     # a figure's own number printed beside it ("average speed was zero !] Fig. 2.10")
                if re.match(r"[a-z]?\s*[A-Z(]|[A-Z]", text[x.end():x.end() + 3]) and \
                        not REFERRING.search(text[max(0, x.start() - 14):x.start()]):
                    return True     # a caption run into the text beside it ("decomposers, Figure 2.5 Fungi: (a) Mucor")
        return False
    if what == "equation":
        rx = re.compile(r"\(\s*" + re.escape(label) + r"\s*[a-z]?\s*\)")
        for _, kind, text in rows:
            x = rx.search(text)
            if x and (kind == "equation" or not re.search(r"(?i)(?:eqs?\.?|equations?)\s*$", text[:x.start()])):
                return True
        return False
    if what == "section":
        rx = re.compile(r"^\s*(?:[A-Z]+\s+)?" + re.escape(label) + r"(?:\.\d+)?\s+\S")
        return any(rx.match(text) for _, _, text in rows)
    if what == "example":
        start = re.compile(r"(?:^|^\S\s*|[⊳▶►•]\s*)(?:Example|EXAMPLE)\s*" + re.escape(label) + r"(?!\d)")
        anywhere = re.compile(r"(?:Example|EXAMPLE)\s*" + re.escape(label) + r"(?!\d)")
        return any(start.search(text) or (kind in ("heading", "aside") and anywhere.search(text)) for _, kind, text in rows)
    if what == "exercise":
        rx = re.compile(r"^\s*" + re.escape(label) + r"(?!\d)\s+[^\d\s]")
        where = zones(rows)["exercises_rows"] or rows      # a chapter whose "Exercises" heading was not read
        return any(rx.match(text) for _, _, text in where)
    return True


def references(rows, number: int | None = None) -> list[dict]:
    """References to another chapter's numbers, and to items of this chapter it never prints."""
    rows = list(rows)
    number = number if number is not None else own_number(rows)
    if number is None:
        return []
    _, starts = _text(rows)
    out, known = [], {}
    for i, (page, kind, text) in enumerate(rows):
        if kind == "running":
            continue
        for m in REF.finditer(text):
            what, key = _kind(m.group("what")), (int(m.group("n")), int(m.group("m")))
            if m.start() == 0 and (kind == "caption" or (CAPTION.match(text) and
                                                         re.match(r"\s*(?:$|[A-Z(])", text[m.end():]))):
                continue                     # the caption itself ("Fig. 8.2 A typical stress-strain curve")
            if key[0] != number:
                if re.search(r"(?i)\bchapter\s+%d\b|\bclass\s+(?:ix|x|xii|9|10|12)\b" % key[0], text):
                    continue                 # the sentence names the other chapter or class
                out.append({"kind": "reference", "says": m.group(0), "start": starts[i] + m.start(), "page": page, "row": i,
                            "why": f"R5 reference: this is chapter {number}, but '{m.group(0)}' has chapter {key[0]}'s "
                                   f"number, a number left from before the 2023 renumbering or another chapter's item; "
                                   f"say what it shows, not its number"})
            else:
                if (what, key) not in known:
                    known[(what, key)] = printed(rows, what, *key)
                if not known[(what, key)]:
                    out.append({"kind": "reference_missing", "what": what, "label": f"{key[0]}.{key[1]}",
                                "says": m.group(0), "start": starts[i] + m.start(), "page": page, "row": i,
                                "why": f"R8 reference: the chapter never prints {what} {key[0]}.{key[1]} itself (cut in "
                                       f"2023, or its caption is inside a picture); check the page, and teach what the "
                                       f"sentence needs without pointing at it"})
    # a chapter whose captions cannot be read (a scanned page) leaves most of its figures "missing": say nothing then
    for what in {f["what"] for f in out if f["kind"] == "reference_missing"}:
        gone = {f["label"] for f in out if f["kind"] == "reference_missing" and f["what"] == what}
        asked = {lab for (w, lab_key), ok in known.items() if w == what for lab in [f"{lab_key[0]}.{lab_key[1]}"]}
        if len(gone) >= 3 and len(gone) >= 0.4 * len(asked):
            out = [f for f in out if not (f["kind"] == "reference_missing" and f["what"] == what)]
    for f in out:
        f.pop("what", None)
        f.pop("label", None)
    return out


def common_words() -> set:
    try:
        lines = COMMON.read_text(encoding="utf-8").splitlines()
    except OSError:
        return set()
    return {w.strip() for w in lines if w.strip() and not w.startswith("#")}


def _stem(word: str) -> str:
    w = word.lower()
    return w[:max(6, len(w) - 4)]


def zones(rows) -> dict:
    """The chapter's rows in its body, its Summary and its exercises, by the headings 'Summary' and 'Exercises'."""
    out, zone = {"body": [], "summary": [], "ponder": [], "exercises": []}, "body"
    for i, (page, kind, text) in enumerate(rows):
        if SUMMARY.match(text) and (kind == "heading" or text.strip().isupper()):
            zone = "summary"
            continue
        if PONDER.match(text) and (kind == "heading" or text.strip().isupper()):
            zone = "ponder"
            continue
        if EXERCISES.match(text) and (kind == "heading" or text.strip().isupper()):
            zone = "exercises"
            continue
        if kind != "running":
            out[zone].append((i, page, kind, text))
    out["exercises_rows"] = [(page, kind, text) for _, page, kind, text in out["exercises"]]
    return out


def orphans(rows, common: set | None = None) -> list[dict]:
    """Technical words of the Summary and the exercises that the chapter's body never uses."""
    rows = list(rows)
    common = common_words() if common is None else common
    z = zones(rows)
    if not z["body"] or not (z["summary"] or z["exercises"]):
        return []
    _, starts = _text(rows)
    # every prefix of six letters or more of the body's words: "chlorophylls" is taught where "chlorophyll" is
    taught = {w.lower()[:k] for _, _, _, text in z["body"] for w in WORD.findall(text.replace("-\n", ""))
              for k in range(6, len(w) + 1)}
    out, seen = [], set()
    for zone, kind, register in (("summary", "summary_orphan", "R8"), ("exercises", "exercise_gap", "R9")):
        found, sentence = [], 0
        for i, page, _, text in z[zone]:
            for m in re.finditer(r"[A-Za-z][a-z]{6,}|[.?!](?=\s|$)", text):
                if m.group(0) in ".?!":
                    sentence += 1            # the sentence a word is in: a cut topic leaves several words in one
                    continue
                w = m.group(0)
                lw = w.lower()
                if lw in seen or len(w) > 20:
                    continue
                if lw in common or lw.rstrip("s") in common or (lw.endswith("es") and lw[:-2] in common):
                    continue
                if EVERYDAY_END.search(lw):
                    continue
                if w[0].isupper() and not TECHNICAL_END.search(lw):
                    continue                 # a name, or a sentence's first word
                if len(w) > 12 and len(RUN_ON.findall(lw)) >= 2:
                    continue                 # words run together by a page the reader could not space
                technical = bool(TECHNICAL_END.search(lw) or TECHNICAL_PART.search(lw))
                if zone == "exercises" and not technical:
                    continue
                if _stem(w) in taught:
                    continue
                seen.add(lw)
                where = "Summary" if zone == "summary" else "an exercise"
                found.append({"kind": kind, "says": w, "start": starts[i] + m.start(), "page": page, "row": i,
                              "sentence": sentence, "technical": technical,
                            "why": f"{register}: {where} uses '{w}', which the chapter's body never uses (a topic cut in "
                                   f"2023, or knowledge from elsewhere); "
                                   + ("do not teach it as this chapter's content" if zone == "summary" else
                                      "teach the basics it needs as extra, or say where it is taught")})
        if len(found) > UNREADABLE:
            continue
        # a Summary word alone in its sentence counts only when it looks like a term of science ("meristematic",
        # "chemosynthetic"); ordinary words ("progeny", "outgrowth") count where the sentence has another orphan
        per = Counter(f["sentence"] for f in found)
        for f in found:
            keep = zone == "exercises" or f["technical"] or per[f["sentence"]] >= 2
            f.pop("sentence")
            f.pop("technical")
            if keep:
                out.append(f)
    return out


# --- what a sentence says is elsewhere, checked where it points (14 December 2026)

# words that say nothing of a topic: grammar, the book's own talk ("discuss", "chapter"), and vague nouns
STOP = set("""a about above after again all already also although always am among an and another any are around as at
be been before being below between both but by can could did do does doing done down during each either else even ever
every few for from further had has have having he her here hers him his how however i if in into is it its itself just
let like made make many may me more most much must my near neither no nor not now of off often on once one only or other
our out over own per perhaps rather same see seen shall she should since so some such than that the their them then
there these they this those though through thus to too under until up upon us very was we well were what when where
whether which while who whom whose why will with within without would yet you your yours
able already chapter chapters unit units section sections part book books class text figure table example exercise
discuss discussed discussing discussion study studied studying learn learnt learned learning read reading dealt deal
dealing describe described explain explained detail details later earlier next previous preceding following last
mention mentioned note noted recall remember shown show shows given give gives various different several certain
aspect aspects phenomenon phenomena concept concepts idea ideas case cases way ways type types kind kinds form forms
thing things fact facts point points also important basic simple general following below above here present
category categories effect effects feature features property properties characteristic characteristics example
examples subject matter cause causes
one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen
nineteen twenty first second third fourth fifth""".split())
NUMW = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
        "eleven": 11, "twelve": 12}
BOOK_REF = re.compile(r"\b(?P<what>Units?|Chapters?|UNIT|CHAPTER)\s+(?P<n>\d{1,2})(?!\.\d|\d)\b")
REL_REF = re.compile(r"(?i)\b(?:the\s+)?(?P<rel>preceding|previous|last|next|following)\s+chapter\b")
OTHER_BOOK = re.compile(r"(?i)\bclass\s+(?:i?x|xi|xii|v?i{0,3}|9|10|11|12)\b|\b(?:text)?book\b|\bpart\s+(?:i|ii|1|2)\b|"
                        r"\blater\s+class|\bearlier\s+class|\bprevious\s+class|\bnext\s+class|\bhigher\s+class")
PROMISE = re.compile(r"(?i)\b(?:discuss(?:ed)?|stud(?:y|ied)|learn|consider(?:ed)?|deal(?:t)?\s+with|take\s+up|"
                     r"describ(?:e|ed)|explain(?:ed)?|return\s+to|come\s+back\s+to|look\s+at|examine[d]?)\b"
                     r"(?P<topic>[^.;:?!]{3,140}?)\s*\b(?P<when>later\s+in\s+(?:this|the)\s+chapter|later\s+in\s+this\s+"
                     r"(?:unit|section)|in\s+(?:the|a)\s+(?:next|later|subsequent|following)\s+sections?)\b")
PROMISE_PASSIVE = re.compile(r"(?i)(?P<topic>[^.;:?!\n]{3,120}?)\s+(?:will|shall)\s+be\s+(?:discussed|studied|explained|"
                             r"described|taken\s+up|dealt\s+with|considered|examined)\s+(?P<when>later\s+in\s+(?:this|the)\s+"
                             r"chapter|later\s+in\s+this\s+(?:unit|section)|in\s+(?:the|a)\s+(?:next|later|subsequent|"
                             r"following)\s+sections?)\b")
RECALL = re.compile(r"(?i)\b(?:recall|remember|as\s+(?:mentioned|discussed|seen|stated|explained|noted|shown)|"
                    r"we\s+have\s+(?:already\s+)?(?:mentioned|discussed|seen|learnt|learned|studied|read|noted|shown|"
                    r"explained)|you\s+have\s+(?:already\s+)?(?:learnt|learned|studied|read|seen))\b[^.?!]{0,60}?"
                    r"\bsections?\s+(?P<sec>\d{1,2}\.\d{1,2}(?:\.\d{1,2})?)")
BACK_COUNT = re.compile(r"(?i)\b(?:these|those|all|its|their)\s+(?P<n>two|three|four|five|six|seven|eight|nine|ten)\s+"
                        r"(?:(?:large|major|main|different|great|important|basic|principal|chief|broad|big)\s+)?"
                        r"(?P<noun>[a-z]{3,}s)\b")
# a sentence that points at a mark on this page ("the underlined zeroes", "shown in bold"), not one that states a
# convention ("names are written in italics", "underlined when handwritten")
FORMAT = re.compile(r"(?i)\bthe\s+underlined\b|\bunderlined\s+(?:digits?|zeros?|zeroes|words?|letters?|parts?|terms?|"
                    r"numbers?|atoms?|groups?)\b|\b(?:given|shown|printed|marked|set|highlighted)\s+in\s+bold\b|"
                    r"\bin\s+bold\s+(?:letters|type|print|face)\b|\bbold(?:face)?\s+(?:letters?|type|print|font)\b|"
                    r"\b(?:words?|terms?|letters?|symbols?)\s+in\s+bold\b|\bprinted\s+in\s+(?:red|blue|green)\b|"
                    r"\bshown\s+in\s+(?:red|blue|green)\s+colou?r\b")
EQ_NUM = re.compile(r"\(\s*(?P<n>\d{1,2})\.(?P<m>\d{1,2})\s*[a-z]?\s*\)\s*$")
SECTION_START = re.compile(r"^\s*(?P<num>\d{1,2}\.\d{1,2}(?:\.\d{1,2})?)\s+[A-Z(‘'\"]")
EQS_PAIR = re.compile(r"(?i)\b(?:from|using|combining|comparing)\s+eqs?\.?\s*\(?\s*(?P<a>\d{1,2}\.\d{1,2})\s*\)?\s*"
                      r"(?:and|&|,)\s*\(?\s*(?P<b>\d{1,2}\.\d{1,2})\s*\)?")
WORDS = re.compile(r"[A-Za-z][A-Za-z’'-]*[A-Za-z]")


def _norm(w: str) -> str:
    """A word as a key: lower case, no possessive, a plural's s off ("rocks" is "rock", "oceans" is "ocean")."""
    w = w.lower().replace("’", "'")
    w = re.sub(r"'s?$", "", w)
    for end, to in (("ies", "y"), ("sses", "ss"), ("es", "e"), ("s", "")):
        if w.endswith(end) and len(w) - len(end) >= 3 and not w.endswith(("ss", "us", "is")):
            return w[:-len(end)] + to
    return w


def _topic(text: str) -> list[str]:
    """A phrase's topic words: its words of four letters or more that are not grammar or the book's own talk."""
    out = []
    for w in WORDS.findall(text):
        k = _norm(w)
        if len(k) >= 4 and k not in STOP and w.lower() not in STOP and not k.isdigit():
            out.append(k)
    return out


_BOUNDS: list = []      # where a heading, caption or label row ends in the rows being checked: a sentence stops there


def _set_bounds(rows) -> None:
    _, starts = _text(rows)
    _BOUNDS[:] = sorted(st + len(t) for st, (_, kind, t) in zip(starts, rows)
                        if st is not None and kind in ("heading", "caption", "label", "table"))


def _sentence(text: str, a: int, b: int) -> tuple[int, int]:
    """The sentence around text[a:b]: from the end of the sentence (or heading) before to the next full stop."""
    left = max(text.rfind(". ", 0, a), text.rfind(".\n", 0, a), text.rfind("? ", 0, a), text.rfind("! ", 0, a))
    s = left + 2 if left >= 0 else 0
    s = max([s] + [x + 1 for x in _BOUNDS if x < a])
    m = re.search(r"[.?!](?=\s|$)", text[b:])
    e = b + m.end() if m else len(text)
    e = min([e] + [x for x in _BOUNDS if x >= b])
    return s, e


def _segment(text: str, a: int, b: int) -> str:
    """The clause of the sentence a mention is in: cut at commas, semicolons and an "and" or "but" between clauses."""
    s, e = _sentence(text, a, b)
    left, right = text[s:a], text[b:e]
    left = re.split(r"[,;:]|\b(?:and|but|while|whereas)\s+(?=(?:in|on|under|we|you|it|this|they)\b)", left)[-1]
    right = re.split(r"[,;:]", right)[0]
    return (left + " " + right).strip()


def _vocab(rows) -> set:
    return {_norm(w) for _, kind, text in rows if kind != "running" for w in WORDS.findall(text)}


def _small_caps(a: str, b: str) -> str:
    """A title printed in small capitals that the text layer split in two lines, the capitals on one ("S R , H | B") and
    the rest of each word on the next ("OLAR ADIATION EAT | ALANCE"): joined back ("SOLAR RADIATION HEAT BALANCE")."""
    if not re.fullmatch(r"[A-Z\s,|–\-:;&()]+", a or "") or re.search(r"[A-Z]{2}", a):
        return ""
    caps, rest = re.findall(r"[A-Z]", a), re.findall(r"[A-Z]{2,}", b or "")
    if len(caps) < 2 or len(caps) != len(rest) or re.search(r"[a-z]", b or ""):
        return ""
    return " ".join(x + y for x, y in zip(caps, rest))


def _title(rows) -> str:
    """A chapter's name: the headings after its "CHAPTER" mark (or on its first page), a small-capitals title joined
    back, less "CHAPTER 8" / "UNIT 2" lines; it ends at the first numbered section or paragraph."""
    if not rows:
        return ""
    first, start = rows[0][0], 0
    for i, (page, kind, text) in enumerate(rows):
        if page > first + 3:
            break
        if re.fullmatch(r"(?i)\s*chapter(?:\s+(?:\d{1,2}|[a-z]{3,9}))?\s*", text) and \
                kind in ("heading", "text") and (kind == "heading" or text.strip()[:7].isupper()):
            # the mark, not a line of prose ending "chapter" nor a picture's word
            start = i
            break
    out, i = [], start
    while i < len(rows) and len(out) < 4:
        page, kind, text = rows[i]
        t = text.strip()
        if page > rows[start][0] + 1:
            break
        merged = _small_caps(t, rows[i + 1][2].strip() if i + 1 < len(rows) else "")
        if merged:
            out.append(merged)
            i += 2
            continue
        if kind == "running" or (re.match(r"(?i)^(?:chapter|unit)\b", t) and len(t) < 25) or not t:
            i += 1
            continue
        if re.match(r"^\d+\.\d", t) or (kind == "text" and len(t.split()) > 5):
            break
        if kind == "heading" or (t.isupper() and len(t) < 60 and kind != "table"):
            out.append(t)
        i += 1
    return " ".join(out)


def book_index(chapters: dict, numbers: dict | None = None) -> dict:
    """A book's contents from its chapters' rows ({code: rows}): {"chapters": {number: {"code", "title", "head",
    "vocab"}}}. ``head`` is the words of the title and of the numbered sections' headings; ``vocab`` every word the
    chapter uses (both as keys, see ``_norm``). ``numbers`` ({code: n}) gives a chapter's number where its own captions
    and headings do not (a chapter with few numbered figures)."""
    out = {}
    for code, rows in chapters.items():
        rows = list(rows)
        n = own_number(rows) or (numbers or {}).get(code)
        if n is None:
            continue
        title = _title(rows)
        heads = [text for _, kind, text in rows if kind in ("heading", "text") and SECTION_START.match(text)
                 and re.match(r"^\s*%d\.\d{1,2}\s" % n, text) and len(text) < 90]
        out[str(n)] = {"code": code, "title": title,
                       "head": sorted(set(_topic(title + " " + " ".join(heads)))),
                       "vocab": sorted(_vocab(rows))}
    return {"chapters": out}


_SUCHI: dict | None = None


def book_of(code: str) -> dict | None:
    """The contents of the book a chapter (a khaka code: "kegy205", "keph203") is in, from the books BIE has read, or
    None. A book in two parts (Physics, Chemistry) numbers its chapters on, so the parts are one book."""
    global _SUCHI
    if _SUCHI is None:
        try:
            _SUCHI = json.loads(gzip.decompress(SUCHI.read_bytes()))
        except (OSError, ValueError):
            _SUCHI = {}
    for book in (_SUCHI.get("books") or {}).values():
        if code in book.get("codes", []):
            this = next((int(n) for n, c in book["chapters"].items() if c["code"] == code), None)
            return {**book, "this": this}         # the chapter's own number, where its captions do not say it
    return None


_COMMON: set | None = None


def _common() -> set:
    """The everyday words (``aam_shabd.txt``) as keys."""
    global _COMMON
    if _COMMON is None:
        _COMMON = {_norm(w) for w in common_words()}
    return _COMMON


def _in_vocab(words: list, vocab) -> list:
    return [w for w in words if w not in vocab]


def book_refs(rows, number: int | None, book: dict | None) -> list[dict]:
    """"Unit 12", "Chapter 8", "the preceding chapter", checked against the book's contents."""
    if not book or number is None:
        return []
    chapters = book.get("chapters") or {}
    if not chapters:
        return []
    text, starts = _text(rows)
    nums = sorted(int(k) for k in chapters)
    out = []
    for m in list(BOOK_REF.finditer(text)) + list(REL_REF.finditer(text)):
        s, e = _sentence(text, m.start(), m.end())
        sentence = text[s:e]
        if OTHER_BOOK.search(sentence):
            continue                                   # "Chapter 9 of Class X", "Part I of this book"
        line_start = text.rfind("\n", 0, m.start()) + 1
        if m.start() == line_start and re.match(r"\s*$", text[m.end():text.find("\n", m.end()) if "\n" in text[m.end():] else len(text)]):
            continue                                   # the chapter's own "UNIT 9" / "CHAPTER 8" line
        what = (m.groupdict().get("what") or "chapter").lower().rstrip("s")
        if m.groupdict().get("rel"):
            rel = m.group("rel").lower()
            n = number - 1 if rel in ("preceding", "previous", "last") else number + 1
        else:
            n = int(m.group("n"))
            if n == number:
                continue
        page_row = max(i for i, st in enumerate(starts) if st is not None and st <= m.start())
        page = rows[page_row][0]
        topic = _topic(_segment(text, m.start(), m.end()))
        ch = chapters.get(str(n))
        if ch is None:
            out.append({"kind": "book_ref", "says": m.group(0), "start": m.start(), "page": page, "row": page_row,
                        "why": f"R5 reference: this book has {what}s {nums[0]} to {nums[-1]}; there is no {what} {n} (a "
                               f"number from before the 2023 cuts and renumbering); say what it is about, not its number"})
            continue
        if m.groupdict().get("rel"):
            common = _common()
            terms = [w for w in topic if len(w) >= 5 and w not in common and not w.endswith(("ed", "ing"))]
            missing = _in_vocab(terms, set(ch["vocab"]))
            if missing and len(missing) * 2 >= len(terms):
                out.append({"kind": "book_ref", "says": m.group(0), "start": m.start(), "page": page, "row": page_row,
                            "why": f"R5 reference: the {m.group('rel').lower()} chapter is {what} {n}, '{ch['title'].title()}', "
                                   f"which never speaks of {', '.join(missing[:3])} (a chapter cut in 2023); teach what the "
                                   f"sentence needs here"})
            continue
        head = set(ch["head"])
        score = len(set(topic) & head)
        best = max(((len(set(topic) & set(c["head"])), int(k)) for k, c in chapters.items() if int(k) not in (n, number)),
                   default=(0, 0))
        if score == 0 and best[0] >= 2:
            c = chapters[str(best[1])]
            out.append({"kind": "book_ref", "says": m.group(0), "start": m.start(), "page": page, "row": page_row,
                        "why": f"R5 reference: {what} {n} of this book is '{ch['title'].title()}'; what the sentence speaks "
                               f"of ({', '.join(sorted(set(topic) & set(c['head'])))}) is {what} {best[1]}, "
                               f"'{c['title'].title()}' (a number left from before the 2023 renumbering)"})
    return out


def _sections(rows) -> list:
    """[(number, first row, last row)] of the chapter's numbered sections, in order."""
    out = []
    for i, (_, kind, text) in enumerate(rows):
        m = SECTION_START.match(text)
        if m and kind in ("heading", "text") and len(text) < 120 and not re.search(r"[.?!]\s*$", text.strip()[:-1] or "."):
            out.append([m.group("num"), i, len(rows) - 1])
    for a, b in zip(out, out[1:]):
        depth = a[0].count(".")
        a[2] = b[1] - 1
        for c in out[out.index(b):]:
            if c[0].count(".") <= depth:
                a[2] = c[1] - 1
                break
    return [tuple(x) for x in out]


def promises(rows) -> list[dict]:
    """"We discuss X later in the chapter": X must come back after it."""
    text, starts = _text(rows)
    out = []
    for rx in (PROMISE, PROMISE_PASSIVE):
        for m in rx.finditer(text):
            words = [w for w in _topic(m.group("topic")) if len(w) >= 5]
            if not words:
                continue
            after = {_norm(w) for w in WORDS.findall(text[m.end():])}
            whole = Counter(_norm(w) for w in WORDS.findall(text))
            gone = [w for w in words if w not in after and whole[w] <= 3]
            if gone:
                i = max(j for j, st in enumerate(starts) if st is not None and st <= m.start())
                out.append({"kind": "promise", "says": m.group(0)[:160], "start": m.start(), "page": rows[i][0], "row": i,
                            "why": f"R9 promise: the chapter says it comes to this {m.group('when')}, but never uses "
                                   f"'{gone[0]}' again (taught in a part cut in 2023); do not promise it, or teach it"})
    return out


def recalls(rows) -> list[dict]:
    """"Recall, in Section 13.1.1, we have mentioned that ...": the section must say it."""
    text, starts = _text(rows)
    secs = _sections(rows)
    out = []
    for m in RECALL.finditer(text):
        sec = next((x for x in secs if x[0] == m.group("sec")), None)
        if sec is None:
            continue                              # a section the chapter never prints: references() says so
        s, e = _sentence(text, m.start(), m.end())
        claim = text[m.end():e]
        claim = claim.split(" that ", 1)[1] if " that " in claim else claim
        sec_text = "\n".join(t for _, k, t in rows[sec[1]:sec[2] + 1] if k != "running")
        said = {w.lower() for w in WORDS.findall(sec_text)}
        before = {w.lower() for w in WORDS.findall(text[:s])}
        new = [w for w in WORDS.findall(claim) if len(w) >= 6 and w.lower() not in STOP and w.lower() not in said
               and w.lower() not in before]
        if new:
            i = max(j for j, st in enumerate(starts) if st is not None and st <= m.start())
            out.append({"kind": "recall", "says": text[m.start():e].strip()[:160], "start": m.start(), "page": rows[i][0],
                        "row": i, "why": f"R9 recall: Section {sec[0]} never says '{new[0]}', and the chapter has not "
                                         f"taught it before; teach it where it is used"})
    return out


def counts(rows) -> list[dict]:
    """"Divided into five oceans ... these four large oceans": one count for one set."""
    text, starts = _text(rows)
    out = []
    for m in BACK_COUNT.finditer(text):
        n, noun = NUMW[m.group("n").lower()], m.group("noun").lower()
        window = text[max(0, m.start() - 400):m.start()]
        if re.search(r"(?i)\b(?:between|among|both)\s+$", text[max(0, m.start() - 12):m.start()]):
            continue                                  # "between these two layers": two of the three
        for x in re.finditer(r"(?i)\b(?P<m>two|three|four|five|six|seven|eight|nine|ten)\s+"
                             r"(?:(?:large|major|main|different|great|important|basic|principal|chief|broad|big)\s+)?"
                             + re.escape(noun) + r"\b", window):
            k = NUMW[x.group("m").lower()]
            if k != n and not re.search(r"(?i)\b(?:of|among)\s+(?:the\s+)?$", window[:x.start()][-12:]):
                i = max(j for j, st in enumerate(starts) if st is not None and st <= m.start())
                out.append({"kind": "count", "says": m.group(0), "start": m.start(), "page": rows[i][0], "row": i,
                            "why": f"R3 count: just before, the text says '{x.group(0)}', here '{m.group(0)}'; one set "
                                   f"has one count"})
                break
    return out


def format_lost(rows) -> list[dict]:
    """"The underlined zeroes": a mark the book prints that the reading and the voice lose."""
    text, starts = _text(rows)
    out = []
    for m in FORMAT.finditer(text):
        i = max(j for j, st in enumerate(starts) if st is not None and st <= m.start())
        out.append({"kind": "format_lost", "says": m.group(0), "start": m.start(), "page": rows[i][0], "row": i,
                    "why": "R1 mark: the sentence points at a mark on the page (an underline, bold, italics, a colour) "
                           "that the text and the voice lose; show the mark on the screen where it is said"})
    return out


def repeated(rows) -> list[dict]:
    """A sentence that opens with eleven words printed again from one of the three sentences just before it ("... the
    blood drained from a convenient artery is pumped into a dialysing unit called artificial kidney. Blood drained from
    a convenient artery is pumped into a dialysing unit after adding ..."): the leftover of an edit. Only the body's
    running text; the Summary (which restates on purpose), tables and numbered exercises are left out."""
    z = zones(rows)
    body_rows = {i for i, *_, kind, _ in z["body"] if kind in ("text", "aside")}
    text, starts = _text(rows)
    sents = [(m.start(), m.group(0)) for m in re.finditer(r"[^.?!]+[.?!](?=\s|$)", text)]
    words = lambda t: [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z’'-]*", t)]      # noqa: E731
    out = []
    for k, (at, sent) in enumerate(sents):
        head = words(sent)[:11]
        if len(head) < 11 or sum(len(w) >= 3 for w in head) < 8:
            continue
        i = max(r for r, st in enumerate(starts) if st is not None and st <= at + len(sent) - len(sent.lstrip()))
        if i not in body_rows or re.match(r"\s*\d+\.\d+\s", rows[i][2]):
            continue
        key = " ".join(head)
        for prev_at, prev in sents[max(0, k - 3):k]:
            if key in " ".join(words(prev)):
                out.append({"kind": "repeated", "says": sent.strip()[:160], "start": at + len(sent) - len(sent.lstrip()),
                            "page": rows[i][0], "row": i,
                            "why": "R4 repeat: this sentence opens with words printed just before (the leftover of an "
                                   "edit); say them once"})
                break
    return out


def eq_stale(rows) -> list[dict]:
    """"From Eqs. (10.15) and (10.16) we have" just after a section's own (10.19) and (10.20): numbers left from before a
    renumbering. Equations combined to go on are almost always the ones just printed."""
    rows = list(rows)
    text, starts = _text(rows)
    printed, secs = {}, _sections(rows)
    for i, (_, kind, t) in enumerate(rows):
        m = EQ_NUM.search(t)
        if m:
            printed.setdefault(f"{m.group('n')}.{m.group('m')}", i)
    out = []
    for m in EQS_PAIR.finditer(text):
        i = max(j for j, st in enumerate(starts) if st is not None and st <= m.start())
        sec = max((x for x in secs if x[1] <= i), key=lambda x: x[1], default=None)
        if sec is None:
            continue
        a, b = printed.get(m.group("a")), printed.get(m.group("b"))
        if a is None or b is None:
            continue
        own = [k for k, r in printed.items() if sec[1] <= r < i]
        just = [k for k, r in printed.items() if i - 14 <= r < i]
        if a < sec[1] and b < sec[1] and len(own) >= 2 and len(just) >= 2:
            out.append({"kind": "eq_stale", "says": m.group(0), "start": m.start(), "page": rows[i][0], "row": i,
                        "why": f"R5 reference: the step combines equations, but ({m.group('a')}) and ({m.group('b')}) "
                               f"belong to an earlier section, and this section has just printed "
                               f"({sorted(just, key=lambda k: printed[k])[-2]}) and ({sorted(just, key=lambda k: printed[k])[-1]}); "
                               f"numbers left from before a renumbering, so say which equations, not their numbers"})
    return out


def reaches(rows, number: int | None = None, book: dict | None = None) -> list[dict]:
    """What a sentence says is elsewhere, checked where it points (see the module's note)."""
    rows = list(rows)
    number = number if number is not None else own_number(rows)
    if number is None and book:
        number = book.get("this")
    _set_bounds(rows)
    out = book_refs(rows, number, book) + promises(rows) + recalls(rows) + counts(rows) + format_lost(rows) + \
        repeated(rows) + eq_stale(rows)
    return sorted(out, key=lambda f: f["start"])


def check_rows(rows, text: str | None = None, number: int | None = None, book: dict | None = None) -> list[dict]:
    """All of this module's findings for a chapter's rows, in text order. ``text`` is accepted for the shape of the other
    registers' ``check`` and must be the rows' own joined text when given."""
    rows = list(rows)
    out = references(rows, number) + orphans(rows) + reaches(rows, number, book)
    return sorted(out, key=lambda f: f["start"])


def rows_of_pages(pages) -> list:
    """Rows from the reader's pages (``bie.brain.pages.load_pages``)."""
    return [(p.number, b.kind or "text", b.text) for p in pages for b in p.blocks]


ITEM_KINDS = {"heading": "heading", "section_heading": "heading", "caption": "caption", "figure_caption": "caption",
              "table_caption": "caption", "table": "table", "diagram_label": "label", "equation": "equation",
              "box": "aside"}


def rows_of_chapter(chapter: dict, ids: list | None = None) -> list:
    """Rows from a chapter map's items in their order: a "Summary" or "Exercises" heading where the items' zone turns to
    it, each item's kind mapped to the reader's kinds. A list given as ``ids`` gets each row's item id (None for the
    added headings)."""
    items = chapter.get("items") or {}
    out, zone = [], "body"
    ids = ids if ids is not None else []

    def page_of(iid: str) -> int:
        m = re.match(r"p(\d+)", iid)
        return int(m.group(1)) if m else 0
    for iid, item in items.items():
        z = item.get("zone") or "body"
        if z != zone:
            if z == "summary":
                out.append((page_of(iid), "heading", "Summary"))
                ids.append(None)
            elif z == "exercise":
                out.append((page_of(iid), "heading", "Exercises"))
                ids.append(None)
            zone = z
        out.append((page_of(iid), ITEM_KINDS.get(item.get("kind") or "", "text"), str(item.get("content") or "")))
        ids.append(iid)
    return out


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    rows, page = [], 0
    for line in (open(args[0], encoding="utf-8") if args else sys.stdin):
        m = re.match(r"=== page (\d+)", line)
        if m:
            page = int(m.group(1))
            continue
        m = re.match(r"\[([a-z]+)\] (.*)", line.rstrip("\n"))
        if m:
            rows.append((page, m.group(1), m.group(2)))
    for f in check_rows(rows):
        print(f"- p{f['page']} [{f['kind']}] '{f['says']}': {f['why']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
