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

A row is ``(page, kind, text)``, the shape of the reader's blocks (``bie.brain.pages``: ``heading``, ``text``,
``caption``, ``label``, ``table``, ``equation``, ``aside``, ``running``). ``check_rows`` gives findings shaped like the
number engine's, ``{"kind", "says", "start", "why", "page"}``, with ``start`` in the text of the rows joined by newlines
(running heads left out). ``rows_of_pages`` and ``rows_of_chapter`` make rows from the reader's pages and from a
chapter map.
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

COMMON = Path(__file__).with_name("aam_shabd.txt")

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


def check_rows(rows, text: str | None = None, number: int | None = None) -> list[dict]:
    """All of this module's findings for a chapter's rows, in text order. ``text`` is accepted for the shape of the other
    registers' ``check`` and must be the rows' own joined text when given."""
    rows = list(rows)
    out = references(rows, number) + orphans(rows)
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
