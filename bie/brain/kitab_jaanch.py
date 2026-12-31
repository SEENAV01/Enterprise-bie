"""What Claude's reading of the whole book found wrong, loose, dated or tricky in each chapter, handed to the script
writer before it writes (Raasta 2d, half A; NIYAM S-13, S-14).

Navin, 10 December 2026, 07:29: "kuchh miss mat karna kitabon wale kaam mein"; 11:28: the books' text half of 2d beside
the film line. The 62 khakas (``docs/vision/khaka/ke*.md``) hold, section by section, the book's errors, slips and dated
facts, its traps, its qualifiers and its sensitive content; ``JAANCH.md`` holds every "the book is wrong" claim checked
again (on the page image where a symbol or a number decides it) and placed in a class. Until now none of it reached the
writer as data: Chapter 11's were fixed by hand in the script rounds (jobs fx1-fx11). This module reads them into one
register per chapter and gives the writer the items of the section it is writing.

How the writer uses them (the skill's rules): an error is taught right, the book's own word kept for the exam (S-14);
a trap is met head on; a qualifier is kept ("zyadatar", "is model mein"); a dated fact gets today's value with its year;
no line tells the learner the book is wrong, and no caution line reaches the screen (D1-06). Claude's analysis, not BIE
output; a claim the page image has not confirmed is never called a book error (JAANCH's lesson).

    python3 -m bie.brain.kitab_jaanch kebo111 [--heading 11.6.3]

``by_code`` (part 4, 11 December 2026) adds what BIE's own checks find in the chapter map's text, for any chapter, with
or without a khaka: the misprints, dated facts and the fact, claim, qualifier, history, sensitive-word and misconception
registers per heading; the references to cut or renumbered items; the Summary's and the exercises' words the body never
teaches.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KHAKA = ROOT / "docs" / "vision" / "khaka"
SCHEMA = "bie.kitab-jaanch/1"

# a labelled bullet of a khaka's section ("- **Traps:**", "- **Book errors and outdated figures (each checked):**") and the
# kind of item it holds for the writer
LABEL = re.compile(r"^- \*\*(?P<label>[^*]+?)\*\*\s*(?P<rest>.*)$")
KINDS = (
    ("galti", re.compile(r"(?i)error|slip|stale|inconsisten|against science|out of order|misprint")),
    ("jaal", re.compile(r"(?i)\btraps?\b|misconception")),
    ("shart", re.compile(r"(?i)qualifier")),
    ("sanvedan", re.compile(r"(?i)sensitive")),
    ("hisaab", re.compile(r"(?i)recomputed|^checked")),
)
HOW = {
    "galti": "the book's error, slip or dated figure: teach it right; keep the book's own word for the exam and say the "
             "right science beside it (S-14); a dated figure gets today's value with its year; never say the book is wrong",
    "jaal": "a trap learners fall into: meet it head on in the teaching, with the reason",
    "shart": "a qualifier: keep the limit (\"zyadatar\", \"aam taur par\", \"is model mein\") where the book or the science allows "
             "exceptions",
    "sanvedan": "sensitive content: say it with care, no fear or blame",
    "hisaab": "numbers recomputed by code: use the recomputed values",
    "code": "found by BIE's code in the chapter's own text (misprints, dated facts, the fact, claim, qualifier, history, "
            "sensitive-word and misconception registers, references to cut or renumbered items): use the right form and "
            "the right science; a reference to a cut figure is taught without pointing at it",
}
TITLE = re.compile(r"^# Khaka:\s*(?P<title>.+?)\s*\((?P<code>ke[a-z]{2}\d{3})\)\s*$")
SECTION = re.compile(r"^###\s+(?P<title>.+?)\s*$")
NUMBER = re.compile(r"(?<![\d.])(\d{1,2}\.\d{1,2})(?:\s*[–-]\s*(\d{1,2}\.\d{1,2}))?")


def chapters() -> dict:
    """{code: {"title": the khaka's title line, "name": the chapter's own name, "subject": ..., "number": int}} for every
    khaka."""
    out = {}
    for path in sorted(KHAKA.glob("ke*.md")):
        first = path.read_text(encoding="utf-8").splitlines()[0]
        m = TITLE.match(first)
        if not m:
            continue
        title = m.group("title")
        # "Physics 11, Chapter 5, Work, Energy and Power": the name is all after the chapter's number, commas and all
        n = re.search(r"\b(?:Chapter|Unit)\s+(\d+),\s*(.+)$", title)
        out[m.group("code")] = {"title": title, "name": n.group(2).strip() if n else title, "subject": title.split(",")[0],
                                "number": int(n.group(1)) if n else 0}
    return out


def _kind(label: str) -> str:
    return next((k for k, rx in KINDS if rx.search(label)), "")


def _numbers(title: str) -> list:
    """The book's section numbers a khaka section covers ("11.5–11.6 Light reaction" → 11.5, 11.6)."""
    out = []
    for a, b in NUMBER.findall(title):
        if b and a.split(".")[0] == b.split(".")[0]:
            major, lo, hi = a.split(".")[0], int(a.split(".")[1]), int(b.split(".")[1])
            out += [f"{major}.{k}" for k in range(lo, hi + 1)]
        else:
            out += [a] + ([b] if b else [])
    return list(dict.fromkeys(out))


def sections(code: str) -> list:
    """A khaka's sections with the items the writer needs: [{"title", "numbers", "items": [{"kind", "label", "text"}]}]."""
    lines = (KHAKA / f"{code}.md").read_text(encoding="utf-8").splitlines()
    out, current, item, inside = [], None, None, False
    for line in lines:
        if line.startswith("## "):
            inside = line.strip() == "## Section by section"
            current, item = None, None
            continue
        if not inside:
            continue
        m = SECTION.match(line)
        if m:
            current = {"title": m.group("title"), "numbers": _numbers(m.group("title")), "items": []}
            out.append(current)
            item = None
            continue
        if current is None:
            continue
        m = LABEL.match(line)
        if m:
            label = re.sub(r"\s*\([^)]*\)\s*$", "", m.group("label").strip().rstrip(":").strip())
            kind = _kind(label)
            item = {"kind": kind, "label": label, "text": m.group("rest").strip()} if kind else None
            if item:
                current["items"].append(item)
            continue
        if item is not None and line.startswith("  ") and line.strip():
            item["text"] = (item["text"] + "\n" + line.rstrip()).strip()
        elif line.strip() and not line.startswith(" "):
            item = None
    for s in out:
        for it in s["items"]:
            it["text"] = re.sub(r"\n\s+", "\n", it["text"]).strip()
    return [s for s in out if s["items"]] if out else []


def faults(code: str) -> list:
    """The khaka's predicted faults and the check each needs: [{"fault", "check"}]."""
    rows, inside = [], False
    for line in (KHAKA / f"{code}.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            inside = line.strip() == "## Predicted faults and their checks"
            continue
        if inside and line.startswith("|") and not re.match(r"^\|\s*-+", line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 2 and cells[0] != "Fault":
                rows.append({"fault": cells[0], "check": cells[1]})
    return rows


def checked() -> dict:
    """JAANCH's checked claims by chapter code: {code: [{"class", "note"}]}."""
    names = {}
    for code, c in chapters().items():
        subject = c["subject"].split()[0]
        book = ""
        if subject == "Geography":           # JAANCH names the two geography books Bharat and Bhautik
            book = " (Bhautik)" if "Fundamentals" in c["title"] else " (Bharat)"
        names[f"{subject}{book} {c['number']} ({c['name']})".lower()] = code
    out: dict = {}
    for line in (KHAKA / "JAANCH.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ") or line.startswith("| Chapter") or line.startswith("| Class"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 3:
            continue
        code = names.get(cells[0].lower())
        if code:
            out.setdefault(code, []).append({"class": cells[1], "note": cells[2]})
    return out


def by_code(chapter: dict) -> dict:
    """What BIE's code finds in a chapter map's own text (part 4, 11 December 2026), for any book, with or without a
    khaka: {"headings": {number: [item]}, "chapter": [item]}. Each heading's items run through the name register
    (misprints, renamed places, confused terms; ``naam``), the scientific names (``jeev``), the chemical names through
    OPSIN (``rasayan``), the scales whose "more" can be read two ways (``paimana``), the dated facts (``taaza``) and the fact, claim, qualifier,
    history, sensitive-word and misconception registers (``tathya``); the whole chapter's references, Summary and
    exercises through ``mel`` (a reference goes to the heading of its item; the Summary's and the exercises' words
    to the chapter; ``mel.reaches`` too, with the book's contents where BIE has read the book: "Unit 12", "the
    preceding chapter", a promise the chapter does not keep, a recall of what a section never said, two counts for one
    set, a mark the voice loses, a repeated sentence). An item is {"kind": "code", "label": the finding's kind, "text":
    what it says and why}."""
    from bie.brain import jeev, mel, naam, paimana, rasayan, studio_script, taaza, tathya
    items = chapter.get("items") or {}
    heads = studio_script.headings(chapter)
    head_of = {iid: h["number"] for h in heads for iid in h["items"]}
    out: dict = {"headings": {}, "chapter": []}

    def add(where: list, kind: str, says: str, why: str) -> None:
        row = {"kind": "code", "label": kind, "text": f"'{says.strip()[:120]}': {why}"}
        if row not in where:
            where.append(row)
    texts = ["\n".join(str((items.get(i) or {}).get("content") or "") for i in h["items"]) for h in heads]
    names = rasayan.check_many(texts)       # chemical names through OPSIN: two runs of the parser for the chapter
    for h, text, chem in zip(heads, texts, names):
        found = naam.check(text) + jeev.check(text) + taaza.check(text) + tathya.check(text) + [dict(f, kind="paimana") for f in paimana.check(text)]
        for f in sorted(found, key=lambda f: f["start"]) + chem:
            add(out["headings"].setdefault(h["number"], []), f["kind"], f["says"], f["why"])
    ids: list = []
    rows = mel.rows_of_chapter(chapter, ids)
    number = next((int(h["number"].split(".")[0]) for h in heads if re.match(r"^\d+\.", h["number"] or "")), None)
    # a sentence that points elsewhere, checked where it points: the book's contents (when BIE has read the book),
    # the chapter's own promises, recalls, counts and marks (mel.reaches, 14 December 2026)
    book = mel.book_of(code_of(chapter))
    for f in mel.references(rows, number) + mel.reaches(rows, number, book):
        head = head_of.get(ids[f["row"]] or "")
        add(out["headings"].setdefault(head, []) if head else out["chapter"], f["kind"], f["says"], f["why"])
    for f in mel.orphans(rows):
        add(out["chapter"], f["kind"], f["says"], f["why"])
    return out


def register(code: str, chapter: dict | None = None) -> dict:
    """One chapter's register for the writer: the khaka's (``code``) and, with a chapter map, what BIE's code finds in
    the chapter's own text (``by_code``). Either may be empty."""
    c = chapters()[code] if code else {"title": str(((chapter or {}).get("course") or {}).get("title") or "")
                                       if isinstance((chapter or {}).get("course"), dict) else ""}
    # a claim the recheck found was ours (the book is right) never reaches the writer as an error
    rows = [r for r in checked().get(code, []) if r["class"] != "Our mistake"] if code else []
    out = {"schema": SCHEMA, "code": code, "chapter": c["title"], "how": HOW,
           "checked": rows, "sections": sections(code) if code else [], "faults": faults(code) if code else [],
           "note": "Claude's reading of the book (docs/vision/khaka), not BIE output; book errors checked on the page "
                   "image (JAANCH). by_code: found by BIE's code in the chapter's own text."}
    if chapter is not None:
        out["by_code"] = by_code(chapter)
    return out


def code_of(chapter_map: dict) -> str:
    """The khaka code of a chapter map, by its chapter title and course (Class 11 NCERT), or ""."""
    course = chapter_map.get("course") or {}
    titles = [str((chapter_map.get("map") or {}).get("chapter_title") or ""), str(chapter_map.get("chapter_title") or ""),
              str(course.get("title") or "") if isinstance(course, dict) else ""]
    # "11. Photosynthesis in Higher Plants": the chapter's own name, without its number
    titles = [re.sub(r"^\s*(?:chapter|unit)?\s*\d+\s*[.:]\s*", "", t, flags=re.IGNORECASE) for t in titles if t.strip()]
    course = json.dumps(course, ensure_ascii=False) if isinstance(course, dict) else str(course)
    norm = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()      # noqa: E731
    found = [code for code, c in chapters().items() if any(norm(c["name"]) == norm(t) for t in titles)]
    if len(found) > 1:
        subject = next((s for s in ("Biology", "Chemistry", "Physics", "Geography") if s.lower() in course.lower()), "")
        found = [code for code in found if chapters()[code]["subject"].startswith(subject)] or found
    return found[0] if len(found) == 1 else ""


WORD = re.compile(r"[a-z]{4,}")
COMMON = {"what", "where", "when", "which", "with", "from", "that", "this", "their", "they", "into", "about", "some", "other",
          "more", "than", "also", "only", "each", "does", "these", "those", "have", "used", "uses"}


def for_heading(reg: dict, heading: str, name: str = "") -> list:
    """The items of the sections a heading falls in ("11.6.3" is in "11.5–11.6"), most specific section first. A khaka
    whose sections carry no numbers (geography's "The Peninsular Block") is matched by the heading's name: the
    section sharing most of its words, at least two (or one for a one-word name, "Summary")."""
    parts = str(heading).split(".")
    keys = [".".join(parts[:k]) for k in range(len(parts), 1, -1)]
    out = []

    def add(s):
        for it in s["items"]:
            row = dict(it, section=s["title"])
            if row not in out:
                out.append(row)
    for key in keys:
        for s in reg.get("sections") or []:
            if key in s["numbers"]:
                add(s)
    if not out and name:
        words = set(WORD.findall(name.lower())) - COMMON
        best = max(((len(words & (set(WORD.findall(s["title"].lower())) - COMMON)), i)
                    for i, s in enumerate(reg.get("sections") or []) if not s["numbers"]), default=(0, -1))
        if best[0] >= min(2, len(words)) and best[0] > 0:
            add(reg["sections"][best[1]])
    # what BIE's code found in this heading's own text (by_code)
    for it in ((reg.get("by_code") or {}).get("headings") or {}).get(str(heading)) or []:
        row = dict(it, section=str(heading))
        if row not in out:
            out.append(row)
    return out


# -- the book's bold words (16 December 2026): the terms NCERT prints in bold inside its text are the chapter's key terms,
# and the script teaches every one of its heading's ("tap root system", "heterogeneous mixture", "instantaneous
# velocity"). The reader keeps them with their block (``reading.bold_terms``); a chapter map made since carries them as
# ``book_bold``; for a map made before, ``kitab_bold.json.gz`` holds them for the 94 files of the five Class 11 books
# (``tools/kitab_bold.py``, from BIE's own reading).
BOLD_FILE = Path(__file__).with_name("kitab_bold.json.gz")
SUBSCRIPT = str.maketrans("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹", "01234567890123456789")
BOLD_WORD = re.compile(r"[^\W_]+")
BOLD_SMALL = {"a", "an", "the", "of", "and", "or", "in", "on", "to", "by", "for", "with", "as", "at", "is", "its"}


def bold_file() -> dict:
    import gzip
    if not BOLD_FILE.exists():
        return {}
    return json.loads(gzip.decompress(BOLD_FILE.read_bytes()).decode("utf-8")).get("chapters") or {}


def bold_of(chapter: dict) -> dict:
    """{block id: [terms]} of a chapter map: its own ``book_bold``, else the book's by the chapter's code, else {}."""
    own = chapter.get("book_bold")
    if isinstance(own, dict) and own:
        return own
    code = code_of(chapter)
    return bold_file().get(code, {}) if code else {}


def _stems(text: str) -> list:
    out = []
    for w in BOLD_WORD.findall(str(text).translate(SUBSCRIPT).lower()):
        for end in ("ies", "es", "s"):
            if len(w) > 4 and w.endswith(end) and not w.endswith("ss"):
                w = w[: -len(end)] + ("y" if end == "ies" else "")
                break
        out.append(w)
    return out


def taught(term: str, text: str) -> bool:
    """Whether a text says a bold term: every word of it but the small ones, in any order (plurals and C₄/C4 alike)."""
    need = [w for w in _stems(term) if w not in BOLD_SMALL] or _stems(term)
    have = set(_stems(text))
    return bool(need) and all(w in have for w in need)


def bold_for_heading(chapter: dict, number: str) -> list:
    """The bold terms of a heading's own book items, in the book's order, each once: [term]."""
    from bie.brain import studio_script
    bold = bold_of(chapter)
    if not bold:
        return []
    head = next((h for h in studio_script.headings(chapter) if h["number"] == number), None)
    if head is None:
        return []
    parts: dict = {}                    # a line cut in parts keeps its id, the further parts "<id>.2": one line's terms
    def order(key):
        base, _, part = str(key).partition(".")
        return base, int(part) if part.isdigit() else 1
    for key in sorted(bold, key=order):
        parts.setdefault(str(key).split(".")[0], []).extend(bold[key])
    out, seen = [], set()
    for iid in head["items"]:
        for bid in (chapter.get("items") or {}).get(iid, {}).get("block_ids") or []:
            for term in (bold.get(bid) if "." in str(bid) else parts.get(str(bid))) or []:
                key = " ".join(_stems(term))
                if key and key not in seen:
                    seen.add(key)
                    out.append(term)
    return out


def main(argv=None) -> int:
    args = list(argv if argv is not None else sys.argv[1:])
    if not args:
        print(json.dumps({code: c["title"] for code, c in chapters().items()}, ensure_ascii=False, indent=1))
        return 0
    reg = register(args[0])
    if "--heading" in args:
        items = for_heading(reg, args[args.index("--heading") + 1],
                            args[args.index("--name") + 1] if "--name" in args else "")
        for it in items:
            print(f"[{it['kind']}] {it['section']}: {it['label']}: {it['text']}")
        return 0
    print(json.dumps(reg, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
