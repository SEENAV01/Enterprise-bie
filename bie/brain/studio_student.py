"""The AI student and the blind second reviewer: the layers of the 10th-pass review after BIE's own code checks (design v2,
padav 2a; Navin, 4 December 2026: "10th class ke bache ki tarah review karna ... tum hi review karo yeh sochke ki tumhe 10th
ki ncert ka gyan hai ... aur ab tumhe teacher 11th class ki biology chapter se chapter padha raha hai").

**AI student** (``student``). A fresh model reads only BIE's script of a chapter, never the book, and answers questions
made from the book: one per teachable item (Section 1's own understanding question for the item whose basis is the book,
with its answer) and every exercise of the book. It cites the script lines it used and says "not found" instead of
filling a gap from what it already knows: an AI already knows biology, so code checks that each answer's words stand in
the lines it cites and sends back any answer that does not. A second call, which sees the book's answer and never the
script, grades each answer. Every answer that is wrong, partial or missing points to the script point that teaches its
item:

* ``not_taught``: no point of the script teaches the item (BIE's coverage check should already stop this);
* ``not_found``: a point teaches the item, yet a learner reading the script cannot find the idea;
* ``script_wrong``: the lines the student used say something false against the book;
* ``unclear``: the lines are true, but a learner who reads them comes away with a wrong idea;
* ``incomplete``: part of the book's idea is there, part is not.

**Blind second reviewer** (``review``). Another brain than the writer (Codex on the ChatGPT plan: another provider, as the
VISION asks of a reviewer) reads one heading's book items and its script, never Claude's review, and lists what is wrong,
misleading, unclear to a 10th-pass learner, or missing, each finding on a script line, quoted exactly (code checks the
quote).

**Code after the student** (seekh from st1, 4 December 2026). Of the student's 36 "partly" answers on chapter 11, every one
of the 22 checked by hand had its missing part in the script: the student answers briefly and drops a part, and a few
questions made from the book make no sense without the book ("What is the answer?"). So:

* ``context_free``: a question that cannot be understood without the book page is not asked; it is listed under
  ``skipped`` with its reason;
* ``in_script``: for every gap the student shows, code looks for the missing part's terms (English, or the Hinglish
  words the script uses for them) in one point of the script. ``code_check`` is "in_script" (the script has it in that
  point: the student dropped it), "not_found_by_code" (look at it: the script may lack it, or say it in other words) or
  "unknown" (too few terms to tell). It is a pointer for the review page, never a verdict.

Neither layer changes the script: both write findings for Navin's review page. The script's own checks stay BIE's code
(``studio_script.problems``: every item in exactly one point, terms opened, the teacher's way).
"""
from __future__ import annotations

import json
import math
import re

from . import studio_script
from .studio import ask

S = {"type": "string"}
B = {"type": "boolean"}

GROUNDED = 0.5        # an answer whose content words stand in its cited lines less than this share is sent back
MAX_LINES = 8         # lines one answer may cite
VERDICTS = ("right", "partly", "wrong")
KINDS = ("not_taught", "not_found", "script_wrong", "unclear", "incomplete")
REVIEW_KINDS = ("wrong", "misleading", "unclear", "missing", "outside_wrong")
EXERCISES = "exercises"
FIGURE_KINDS = ("diagram", "diagram_label", "caption")   # an item the book shows in a figure: the film's picture carries it
IN_SCRIPT = 0.7       # weighted share of a gap's terms one point must hold to call it "in the script"
CHECKED = ("incomplete", "not_found", "unclear", "script_wrong")   # findings whose missing part code looks for

# a question that cannot stand without the book page in front of the learner (st1: "What is the answer?", "Why does the
# book ask this ...", "the following table")
CONTEXT_FREE = re.compile(r"^\W*what is the answer\W*$|\bwhy does the (?:book|text|page|author) (?:ask|pause)\b"
                          r"|\b(?:this|that) question\b|\bthe following\b", re.I)

# English words of the book's answers and the roots the script's Roman Hinglish uses for them
HINGLISH = {
    "blue": ("neel",), "red": ("laal",), "green": ("hara", "hare", "hari"), "yellow": ("peel",), "light": ("roshni",),
    "sunlight": ("dhoop", "roshni"), "dark": ("andher",), "darkness": ("andher",), "water": ("paani",),
    "leaf": ("patti", "patt"), "leave": ("patti", "patt"), "plant": ("paudh", "paudhe"), "air": ("hawa",),
    "food": ("khana",), "heat": ("garmi",), "temperature": ("garmi", "taapmaan"), "energy": ("urja", "energy"),
    "release": ("chhod", "nikal"), "released": ("chhod", "nikal"), "absorb": ("sokh",), "absorbed": ("sokh",),
    "split": ("tod", "toot"), "splitting": ("tod", "toot"), "breakdown": ("toot", "tod"), "wall": ("deewa",),
    "essential": ("zaroori",), "necessary": ("zaroori",),
    "bubble": ("bulbul",), "sugar": ("sugar", "cheeni"), "starch": ("starch",), "gas": ("gas",),
}

# everyday words of the script's Roman Hinglish and of English that carry no idea; an answer's grounding is measured on
# the rest
STOP = frozenset("""
aap aapka aapki aapke abhi agar andar apna apne apni aur baad bahar bahut bhi chahiye dekho dono ek fir hai hain ham hamein
hum humein hota hoti hote hua hue hui inka inke inki iska iske iski isliye jaata jaate jaati jab jaise jahan jo kaam kab
kahan kaise karta karte karti kaun kuch kuchh kya kyon kyunki lekin liye matlab mein nahi nahin neeche pehle phir sabse
sirf tab tak toh upar usi uska uske uski wahi wala wale wali waise wahan yaani yahan yahi yeh unka unke unki
about also because been from have into just like more most only other over same some such than that their them then
there these they this those very what when where which while with would your
""".split())
TERM_STOP = STOP | frozenset("""
does each part only some such other answer book page text figure shows show stated state states describe described
given gives first second also being were have been into from that this what which when where they them their then
than more most these those include includes including identify identified relation relationship example
""".split())

STUDENT_RULES = """You are a student of {course}. You have just watched a teacher's lessons; every line the teacher
said is below, each with its id. Pretend you know nothing about this subject beyond class 10 except what these lines say.

Answer each question below ONLY from these lines:
- For each answer give "lines": the ids of the lines you used (1 to {max_lines}).
- Answer in 1 to 4 short sentences, in the words of the lines themselves (Roman Hinglish as they are written).
- When a question asks for several things (a setup and its result, how and why, a list), answer every part of it.
- If the lines do not give the answer, set "found" to false, "answer" to "" and "lines" to []. Never fill a gap from
  your own knowledge, even when you know the answer: a gap you fill hides a gap in the lessons, which is what this test
  looks for.
- If the lines give only part of the answer, answer that part (found true).
Answer every question, once each, by its id."""

GRADE_RULES = """You are a strict teacher of {course}, grading a student's answers. For each question you get the book's
own answer (for an exercise, the book's text is given once, below), the student's answer and the lesson lines the student
used.

For each question give:
- "verdict": "right" when the book's key idea is there and nothing in the answer is false; "partly" when some of the key
  idea is there and nothing is false; "wrong" when something in it is false, or its idea is a different one.
- "missing_part": what the book's answer has that the student's answer lacks ("" when right).
- "lines_wrong": true only when the lesson lines themselves say something false against the book; false when the lines
  are true and the student misread them or they are only incomplete.
- "why": one short sentence.
Grade every question, once each, by its id. Judge the idea, not the language: the student writes in Roman Hinglish."""

REVIEW_RULES = """You are a careful reviewer of {course} lessons. Below are one heading's book items (the textbook's own
content, with ids) and every line a teacher's script says for that heading (with ids). The script teaches class 11
learners who know only class 10 science; it may add knowledge beyond the book when that serves the exam.

List the script's faults, each on the line where it sits:
- "wrong": the line says something false (against the book or against settled science);
- "misleading": true words that will leave a learner with a wrong idea (a misconception planted, a cause swapped, a
  part named for another);
- "unclear": a 10th-pass learner cannot follow the line (a word never explained, a jump in the reasoning);
- "missing": an idea of the book items that no line teaches ("line": the id of the line after which it belongs);
- "outside_wrong": knowledge beyond the book that is wrong or does not serve the learner.
For each give "line" (an id from the list), "says" (the exact words of that line you mean, copied; "" for missing),
"why" (one or two sentences) and "book" (the book item's id it goes against or leaves out, or "").
Do not list matters of taste or style: only what would make a learner learn something wrong or fail to learn the book.
If the heading has no fault, give an empty list. Then one "summary" sentence."""

STUDENT_SCHEMA = studio_script._obj({"answers": studio_script._arr(studio_script._obj(
    {"id": S, "found": B, "answer": S, "lines": studio_script._arr(S)}))})
GRADE_SCHEMA = studio_script._obj({"grades": studio_script._arr(studio_script._obj(
    {"id": S, "verdict": {"type": "string", "enum": list(VERDICTS)}, "missing_part": S, "lines_wrong": B, "why": S}))})
REVIEW_SCHEMA = studio_script._obj({"findings": studio_script._arr(studio_script._obj(
    {"line": S, "kind": {"type": "string", "enum": list(REVIEW_KINDS)}, "says": S, "why": S, "book": S})),
    "summary": S})


def _name(number: str) -> str:
    return {"": "Opening", studio_script.RECAP: "Recap", EXERCISES: "Exercises"}.get(number, number)


def wanted_numbers(chapter: dict, wanted) -> list:
    """Heading numbers from heading numbers or film ids ("11.6.3" or "h11-6-3"); all body headings when none."""
    numbers = [h["number"] for h in studio_script.headings(chapter)]
    asked = [str(w).strip() for w in (wanted or []) if str(w).strip()]
    if not asked:
        return numbers
    by_film = {studio_script.film_id(n): n for n in numbers}
    return [n for n in numbers if n in asked or _name(n) in asked or any(by_film.get(a) == n for a in asked)]


def line_index(script: dict) -> dict:
    """{line id: {"text", "point", "heading"}} for every line the script says; a line's id is its point's id and its
    place in the point ("11.6.3-k4.2")."""
    out = {}
    for part in script.get("parts") or []:
        for point in part.get("points") or []:
            for n, text in enumerate(point.get("says") or [], 1):
                out[f"{point.get('id')}.{n}"] = {"text": str(text), "point": point.get("id"),
                                                 "heading": part.get("section", "")}
    return out


def taught_by(script: dict) -> dict:
    """{item id: [(heading, point id)]}: the points whose "teaches" lists the item."""
    out = {}
    for part in script.get("parts") or []:
        for point in part.get("points") or []:
            for item in point.get("teaches") or []:
                out.setdefault(item, []).append((part.get("section", ""), point.get("id")))
    return out


def _book_question(item: dict):
    asks = [t for t in item.get("teacher_understanding") or []
            if t.get("basis") == "book" and str(t.get("question") or "").strip() and str(t.get("answer") or "").strip()]
    if not asks:
        return None
    return sorted(asks, key=lambda t: t.get("depth") or 9)[0]


def context_free(question: str) -> bool:
    """True for a question that cannot be understood without the book page ("What is the answer?")."""
    return bool(CONTEXT_FREE.search(str(question or "")))


def quiz(chapter: dict, script: dict, wanted=None, *, exercises: bool = True, skipped=None) -> list:
    """The student's questions: one per teachable item of the wanted headings (its book-based understanding question),
    put with the heading whose point teaches the item (else its own heading), and the book's exercises. A question that
    cannot stand without the book page is not asked; it goes to ``skipped`` (a list) when one is given."""
    numbers = wanted_numbers(chapter, wanted)
    items, teach = chapter.get("items") or {}, taught_by(script)
    out = []
    for heading in studio_script.headings(chapter):
        if heading["number"] not in numbers:
            continue
        for item_id in heading["items"]:
            item = items.get(item_id) or {}
            asked = _book_question(item)
            if not asked:
                continue
            if context_free(asked["question"]):
                if skipped is not None:
                    skipped.append({"item": item_id, "heading": heading["number"],
                                    "question": str(asked["question"]).strip(),
                                    "why": "cannot be understood without the book page"})
                continue
            home = (teach.get(item_id) or [(heading["number"], "")])[0][0]
            out.append({"id": f"q{len(out) + 1:03d}", "kind": "understanding", "item": item_id,
                        "item_kind": str(item.get("kind") or ""), "book_heading": heading["number"], "heading": home, "taught": item_id in teach,
                        "question": str(asked["question"]).strip(), "answer": str(asked["answer"]).strip(),
                        "item_text": str(item.get("content") or "")[:800]})
    if exercises and not wanted:
        for item_id in studio_script.exercises(chapter):
            item = items.get(item_id) or {}
            text = str(item.get("content") or "").strip()
            if text:
                out.append({"id": f"q{len(out) + 1:03d}", "kind": "exercise", "item": item_id, "item_kind": "question",
                            "book_heading": EXERCISES,
                            "heading": EXERCISES, "taught": True, "question": text, "answer": "", "item_text": text})
    return out


def book_text(chapter: dict) -> str:
    """The chapter's teachable book items in order, each with its id: what the grader reads for the exercises."""
    lines = []
    for heading in studio_script.headings(chapter):
        for item_id in heading["items"]:
            content = str(((chapter.get("items") or {}).get(item_id) or {}).get("content") or "").strip()
            if content:
                lines.append(f"[{item_id}] {content}")
    return "\n".join(lines)


def _tokens(text: str) -> set:
    words = re.findall(r"[a-z0-9]+", str(text).lower().replace("₂", "2").replace("₃", "3"))
    return {w.rstrip("s") if len(w) > 4 else w for w in words if len(w) >= 4 and w not in STOP}


def grounding(answer: str, cited: list) -> tuple:
    """(share of the answer's content words that stand in the cited lines, the words that do not)."""
    words = _tokens(answer)
    if len(words) < 3:
        return 1.0, []
    seen = set().union(*[_tokens(t) for t in cited]) if cited else set()
    loose = sorted(w for w in words if w not in seen)
    return 1 - len(loose) / len(words), loose


def terms(text: str) -> set:
    """The idea-carrying terms of a text: acronyms and formulas (ATP, RuBP, CO2), numbers, and words of four letters or
    more that are not everyday words (a plural "s" dropped)."""
    flat = str(text).translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉⁺", "0123456789+"))
    out = set()
    for word in re.findall(r"[A-Za-z][A-Za-z0-9+]*|\d+", flat):
        low = word.lower().rstrip("+")
        if word.isdigit() or sum(c.isupper() for c in word) >= 2 or any(c.isdigit() for c in word):
            out.add(low)
        elif len(low) >= 4 and low not in TERM_STOP:
            out.add(low[:-1] if len(low) > 4 and low.endswith("s") else low)
    return out


def script_terms(lines: dict) -> dict:
    """What ``in_script`` searches: every point's terms, text and heading, the script's vocabulary, and how many points
    use each term (a term most points use is weak evidence)."""
    text, home = {}, {}
    for row in lines.values():
        text.setdefault(row["point"], []).append(row["text"])
        home.setdefault(row["point"], row["heading"])
    points = {p: (set().union(*[terms(t) for t in ts]), " ".join(ts).lower(), home[p]) for p, ts in text.items()}
    used = {}
    for words, _, _ in points.values():
        for t in words:
            used[t] = used.get(t, 0) + 1
    return {"points": points, "vocabulary": set(used), "used": used, "n": len(points)}


def _holds(term: str, point: tuple) -> bool:
    words, low = point[0], point[1]
    return term in words or any(root in low for root in HINGLISH.get(term, ()))


def in_script(row: dict, lines: dict, index=None) -> dict:
    """Where code finds a gap's missing part (else the book's answer) among the lines the student read: the points of
    the row's heading (the whole script for an exercise). Each term weighs by how rare it is in the script; the share is
    of the best single point. Only terms the script could hold count (one it uses somewhere, or one with a Hinglish
    root). "in_script" from IN_SCRIPT up, "not_found_by_code" below it, "unknown" with fewer than two terms.

    Measured on st1 (chapter 11): 35 of 46 gaps in_script; the same gaps searched in another, random heading 4 of 46."""
    index = index or script_terms(lines)
    heading = row.get("heading")
    points = {p: v for p, v in index["points"].items() if heading == EXERCISES or v[2] == heading}
    asked = terms(row.get("missing_part") or row.get("book_answer") or "")
    asked = {t for t in asked if t in index["vocabulary"] or t in HINGLISH}
    if len(asked) < 2 or not points:
        return {"code_check": "unknown", "point": "", "share": 0.0, "terms": sorted(asked), "held": []}
    weight = {t: math.log((index["n"] + 1) / (index["used"].get(t, 0) + 1)) + 0.1 for t in asked}
    best = max(sorted(points), key=lambda p: sum(w for t, w in weight.items() if _holds(t, points[p])))
    held = sorted(t for t in asked if _holds(t, points[best]))
    share = round(sum(weight[t] for t in held) / sum(weight.values()), 2)
    return {"code_check": "in_script" if share >= IN_SCRIPT else "not_found_by_code", "point": best, "share": share,
            "terms": sorted(asked), "held": held}


def _lines_text(lines: dict, ids=None) -> str:
    return "\n".join(f"{lid}: {row['text']}" for lid, row in lines.items() if ids is None or lid in ids)


def student_messages(lines: dict, questions: list, *, course: str) -> list:
    asked = [{"id": q["id"], "question": q["question"]} for q in questions]
    return [{"role": "system", "content": STUDENT_RULES.format(course=course or "class 11", max_lines=MAX_LINES)},
            {"role": "user", "content": "The lesson lines:\n\n" + _lines_text(lines)
             + "\n\nThe questions:\n" + json.dumps(asked, ensure_ascii=False, indent=1)}]


def student_problems(answer, questions: list, lines: dict) -> list:
    if not isinstance(answer, dict) or not isinstance(answer.get("answers"), list):
        return ['the answer is not a JSON object with an "answers" list']
    out, seen = [], {}
    for row in answer["answers"]:
        qid = str((row or {}).get("id") or "")
        seen[qid] = seen.get(qid, 0) + 1
    ids = [q["id"] for q in questions]
    missing = [i for i in ids if i not in seen]
    if missing:
        out.append("no answer for " + ", ".join(missing[:20]) + ": answer every question (found false when the lines do "
                   "not say it)")
    extra = [i for i in seen if i not in ids]
    if extra:
        out.append("answers for ids that are not questions: " + ", ".join(extra[:10]))
    twice = [i for i, n in seen.items() if n > 1 and i in ids]
    if twice:
        out.append("answered more than once: " + ", ".join(twice[:10]))
    loose_rows = []
    for row in answer["answers"]:
        qid, cited = str(row.get("id") or ""), [str(x) for x in row.get("lines") or []]
        text, found = str(row.get("answer") or "").strip(), bool(row.get("found"))
        if qid not in ids:
            continue
        if found and (not text or not cited):
            out.append(f"{qid}: found is true, so give the answer and the ids of the lines you used")
        if not found and (text or cited):
            out.append(f"{qid}: found is false, so the answer is \"\" and lines is []")
        bad = [c for c in cited if c not in lines]
        if bad:
            out.append(f"{qid}: {', '.join(bad[:4])} are not ids of the lesson lines; cite the ids exactly as given")
        if len(cited) > MAX_LINES:
            out.append(f"{qid}: cite at most {MAX_LINES} lines, the ones that say the answer")
        if found and text and cited and not bad:
            share, loose = grounding(text, [lines[c]["text"] for c in cited])
            if share < GROUNDED:
                loose_rows.append(f"{qid}: these words of your answer are not in the lines you cite: "
                                  f"{', '.join(loose[:8])}; answer only what the lines say, in their words, or set "
                                  "found false")
    return out + loose_rows[:12]


def grade_messages(rows: list, lines: dict, *, course: str, book: str = "") -> list:
    shown = []
    for q, a in rows:
        shown.append({"id": q["id"], "question": q["question"],
                      "book_answer": q["answer"] or "(an exercise: judge it from the book's text below)",
                      "student_answer": a.get("answer", ""),
                      "lines_used": {c: lines[c]["text"] for c in a.get("lines") or [] if c in lines}})
    text = "The answers to grade:\n" + json.dumps(shown, ensure_ascii=False, indent=1)
    if book:
        text += "\n\nThe book's text (for the exercises):\n" + book
    return [{"role": "system", "content": GRADE_RULES.format(course=course or "class 11")},
            {"role": "user", "content": text}]


def grade_problems(answer, ids: list) -> list:
    if not isinstance(answer, dict) or not isinstance(answer.get("grades"), list):
        return ['the answer is not a JSON object with a "grades" list']
    got = [str((g or {}).get("id") or "") for g in answer["grades"]]
    out = []
    missing = [i for i in ids if i not in got]
    if missing:
        out.append("no grade for " + ", ".join(missing[:20]))
    twice = sorted({i for i in got if got.count(i) > 1})
    if twice:
        out.append("graded more than once: " + ", ".join(twice[:10]))
    bad = [str(g.get("id")) for g in answer["grades"] if g.get("verdict") not in VERDICTS]
    if bad:
        out.append("verdict must be right, partly or wrong: " + ", ".join(bad[:10]))
    return out


def kind_of(question: dict, answer: dict, grade: dict) -> str:
    """The finding a question's result makes ("" when the student was right)."""
    if not answer.get("found"):
        return "not_found" if question.get("taught") else "not_taught"
    verdict = grade.get("verdict")
    if verdict == "wrong":
        return "script_wrong" if grade.get("lines_wrong") else "unclear"
    if verdict == "partly":
        return "script_wrong" if grade.get("lines_wrong") else "incomplete"
    return ""


def _by_heading(questions: list) -> dict:
    out = {}
    for q in questions:
        out.setdefault(q["heading"], []).append(q)
    return out


def student(client, model: str, chapter: dict, script: dict, wanted=None, *, course: str = "", max_rounds: int = 2,
            log=None) -> dict:
    """The AI student over the wanted headings of a script (all, and the exercises, when none). Returns the record."""
    lines = line_index(script)
    skipped = []
    questions = quiz(chapter, script, wanted, skipped=skipped)
    usage = {"input_tokens": 0, "output_tokens": 0}
    answers, grades, rounds, problems = {}, {}, {}, {}
    book = book_text(chapter)
    for heading, batch in _by_heading(questions).items():
        shown = lines if heading == EXERCISES else {k: v for k, v in lines.items() if v["heading"] == heading}
        if not shown:                                  # the item's heading has no lines: every answer is a gap
            for q in batch:
                answers[q["id"]] = {"id": q["id"], "found": False, "answer": "", "lines": []}
            problems[_name(heading)] = ["the script has no lines for this heading"]
            continue
        result = ask(client, model, student_messages(shown, batch, course=course), STUDENT_SCHEMA,
                     lambda a, b=batch, s=shown: student_problems(a, b, s), max_rounds=max_rounds)
        for key in usage:
            usage[key] += result["usage"].get(key, 0)
        rounds[_name(heading)] = len(result["rounds"])
        if result["problems"]:
            problems[_name(heading)] = result["problems"]
        got = {str(a.get("id")): a for a in (result["answer"] or {}).get("answers") or [] if isinstance(a, dict)}
        for q in batch:
            a = dict(got.get(q["id"]) or {"found": False, "answer": "", "lines": []})
            a["lines"] = [str(c) for c in a.get("lines") or [] if str(c) in lines][:MAX_LINES]
            a["found"] = bool(a.get("found")) and bool(str(a.get("answer") or "").strip()) and bool(a["lines"])
            answers[q["id"]] = {"id": q["id"], "found": a["found"], "answer": str(a.get("answer") or "").strip(),
                                "lines": a["lines"] if a["found"] else []}
        found = [(q, answers[q["id"]]) for q in batch if answers[q["id"]]["found"]]
        if found:
            graded = ask(client, model, grade_messages(found, lines, course=course,
                                                       book=book if heading == EXERCISES else ""),
                         GRADE_SCHEMA, lambda g, ids=[q["id"] for q, _ in found]: grade_problems(g, ids),
                         max_rounds=max_rounds)
            for key in usage:
                usage[key] += graded["usage"].get(key, 0)
            for g in (graded["answer"] or {}).get("grades") or []:
                if isinstance(g, dict) and g.get("verdict") in VERDICTS:
                    grades[str(g.get("id"))] = g
            if graded["problems"]:
                problems.setdefault(_name(heading), []).extend("grader: " + p for p in graded["problems"])
        if log:
            log(f"student {_name(heading)}: {len(batch)} questions, {len(found)} found")
    rows = results(questions, answers, grades, script, lines)
    return {"schema": "bie.brain.ai-student/1", "questions": questions, "answers": answers, "grades": grades,
            "rows": rows, "score": score(rows), "skipped": skipped, "rounds": rounds, "problems": problems,
            "usage": usage}


def results(questions: list, answers: dict, grades: dict, script: dict, lines: dict) -> list:
    teach = taught_by(script)
    index = script_terms(lines)
    out = []
    for q in questions:
        a = answers.get(q["id"]) or {"found": False, "answer": "", "lines": []}
        g = grades.get(q["id"]) or {}
        if a.get("found") and not g:                 # found but never graded: counted apart, never as right
            verdict, kind = "ungraded", ""
        else:
            kind = kind_of(q, a, g)
            verdict = "missing" if not a.get("found") else g.get("verdict")
        out.append({"id": q["id"], "kind": q["kind"], "heading": q["heading"], "item": q["item"],
                    "figure": q.get("item_kind") in FIGURE_KINDS,
                    "points": [p for _, p in teach.get(q["item"]) or []], "question": q["question"],
                    "book_answer": q["answer"], "student_answer": a.get("answer", ""), "lines": a.get("lines") or [],
                    "lines_text": [lines[c]["text"] for c in a.get("lines") or [] if c in lines],
                    "verdict": verdict, "finding": kind, "missing_part": str(g.get("missing_part") or ""),
                    "why": str(g.get("why") or "")})
        if kind in CHECKED:
            out[-1]["code"] = in_script(out[-1], lines, index)
    return out


def score(rows: list) -> dict:
    def count(rs):
        c = {v: sum(1 for r in rs if r["verdict"] == v) for v in ("right", "partly", "wrong", "missing", "ungraded")}
        c["questions"] = len(rs)
        c["right_percent"] = round(100 * c["right"] / len(rs)) if rs else 0
        return c
    headings = {}
    for r in rows:
        headings.setdefault(_name(r["heading"]), []).append(r)
    checks = [(r.get("code") or {}).get("code_check") for r in rows if r.get("code")]
    return {"chapter": count(rows), "headings": {h: count(rs) for h, rs in headings.items()},
            "findings": {k: sum(1 for r in rows if r["finding"] == k) for k in KINDS},
            "code_check": {k: checks.count(k) for k in ("in_script", "not_found_by_code", "unknown")}}


KIND_WORDS = {"not_taught": "kisi point ne nahi padhaya", "not_found": "padhaya, par script padhkar mila nahi",
              "script_wrong": "script ki line galat", "unclear": "line sahi, par samajh galat bani",
              "incomplete": "aadha samjha"}


def student_markdown(record: dict, *, title: str = "") -> str:
    """STUDENT.md: what the AI student could and could not learn from the script alone, heading by heading."""
    s = record["score"]["chapter"]
    lines = [f"# AI vidyarthi · {title}", "",
             "Ek naya model sirf script padhta hai (kitab nahi), kitab se bane sawaalon ke jawab deta hai aur har jawab ke "
             "saath script ki line batata hai. Doosra call kitab ka jawab dekhkar jaanchta hai.", "",
             f"**Sahi: {s['right']} / {s['questions']} ({s['right_percent']}%)** · aadha: {s['partly']} · galat: "
             f"{s['wrong']} · script mein nahi mila: {s['missing']}" + (f" · bina jaanch: {s['ungraded']}"
                                                                       if s['ungraded'] else ""), "",
             "| Heading | Sawaal | Sahi | Aadha | Galat | Nahi mila |", "| --- | --- | --- | --- | --- | --- |"]
    for h, c in record["score"]["headings"].items():
        lines.append(f"| {h} | {c['questions']} | {c['right']} | {c['partly']} | {c['wrong']} | {c['missing']} |")
    cc = record["score"].get("code_check") or {}
    if any(cc.values()):
        lines += ["", f"**Code ki jaanch:** {cc.get('in_script', 0)} kamiyon ki baat script ke ek point mein mili (vidyarthi "
                  f"ne chhodi) · {cc.get('not_found_by_code', 0)} ki nahi mili (dekhni hai: shayad script mein nahi, ya "
                  f"doosre shabdon mein) · {cc.get('unknown', 0)} par code kuch keh nahi saka."]
    lines += ["", "## Jahan seekh adhoori rahi", ""]
    for r in record["rows"]:
        if not r["finding"]:
            continue
        lines += [f"**{r['id']} · {_name(r['heading'])} · {KIND_WORDS[r['finding']]}"
                  f"{' · figure ki baat (film ki tasveer bhi dikhayegi)' if r.get('figure') else ''}** ({r['item']}; point "
                  f"{', '.join(r['points']) or '-'})", "", f"- Sawaal: {r['question']}",
                  f"- Kitab: {r['book_answer'] or '(exercise)'}", f"- Vidyarthi: {r['student_answer'] or '(nahi mila)'}"]
        if r["lines"]:
            lines.append(f"- Lines: {', '.join(r['lines'])}")
        if r["missing_part"] or r["why"]:
            lines.append(f"- Kyon: {' '.join(x for x in (r['why'], r['missing_part']) if x)}")
        code = r.get("code") or {}
        if code.get("code_check") == "in_script":
            lines.append(f"- Code: yeh baat script ke point {code['point']} mein hai (vidyarthi ne chhodi)")
        elif code.get("code_check") == "not_found_by_code":
            lines.append("- Code: script ke kisi ek point mein nahi mili; dekhna hai")
        lines.append("")
    if record.get("skipped"):
        lines += ["## Bina kitaab ke samajh na aane wale sawaal (nahi poochhe)", ""]
        lines += [f"- {_name(x['heading'])} ({x['item']}): {x['question']}" for x in record["skipped"]] + [""]
    if record.get("problems"):
        lines += ["## Jaanch ki dikkatein", ""] + [f"- {h}: {'; '.join(p)[:400]}" for h, p in record["problems"].items()]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------------------------------------- reviewer


def heading_book(chapter: dict, number: str) -> str:
    """One heading's book items with their ids (figure labels with their figure), what the reviewer reads."""
    for heading in studio_script.headings(chapter):
        if heading["number"] == number:
            rows = [r for r in heading["rows"] if r.get("content")]
            return "\n".join(f"[{r['id']}] ({r.get('kind', '')}) {str(r['content']).strip()}" for r in rows)
    return ""


def review_messages(chapter: dict, number: str, lines: dict, *, course: str) -> list:
    return [{"role": "system", "content": REVIEW_RULES.format(course=course or "class 11")},
            {"role": "user", "content": f"Heading {number or 'opening'}: the book items\n\n" + heading_book(chapter, number)
             + "\n\nThe script's lines for this heading\n\n" + _lines_text(lines)}]


def _flat(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[“”\"'‘’]", "", str(text))).strip().lower()


def review_problems(answer, lines: dict, book_ids: set) -> list:
    if not isinstance(answer, dict) or not isinstance(answer.get("findings"), list):
        return ['the answer is not a JSON object with a "findings" list']
    out = []
    for n, f in enumerate(answer["findings"], 1):
        if not isinstance(f, dict):
            out.append(f"finding {n}: not an object")
            continue
        line, says = str(f.get("line") or ""), str(f.get("says") or "")
        if f.get("kind") not in REVIEW_KINDS:
            out.append(f"finding {n}: kind must be one of " + ", ".join(REVIEW_KINDS))
        if line not in lines:
            out.append(f"finding {n}: {line or '(empty)'} is not an id of the heading's lines; use the ids exactly as given")
        elif f.get("kind") != "missing" and (not says or _flat(says) not in _flat(lines[line]["text"])):
            out.append(f"finding {n}: \"says\" must copy the words of line {line} exactly")
        if not str(f.get("why") or "").strip():
            out.append(f"finding {n}: say why")
        if f.get("book") and str(f["book"]) not in book_ids:
            out.append(f"finding {n}: book {f['book']} is not an item id of this heading (or leave it \"\")")
    return out


def review(client, model: str, chapter: dict, script: dict, wanted=None, *, course: str = "", max_rounds: int = 2,
           log=None) -> dict:
    """The blind second reviewer over the wanted headings (all when none). Returns the record."""
    all_lines = line_index(script)
    usage = {"input_tokens": 0, "output_tokens": 0}
    headings, problems = {}, {}
    rows = {h["number"]: h for h in studio_script.headings(chapter)}
    for number in wanted_numbers(chapter, wanted):
        lines = {k: v for k, v in all_lines.items() if v["heading"] == number}
        if not lines:
            problems[_name(number)] = ["the script has no lines for this heading"]
            continue
        ids = {r["id"] for r in rows[number]["rows"]}
        result = ask(client, model, review_messages(chapter, number, lines, course=course), REVIEW_SCHEMA,
                     lambda a, s=lines, b=ids: review_problems(a, s, b), max_rounds=max_rounds)
        for key in usage:
            usage[key] += result["usage"].get(key, 0)
        answer = result["answer"] if isinstance(result["answer"], dict) else {}
        kept = []
        for f in answer.get("findings") or []:
            if isinstance(f, dict) and f.get("kind") in REVIEW_KINDS and str(f.get("line") or "") in lines:
                kept.append({**f, "text": lines[f["line"]]["text"], "point": lines[f["line"]]["point"]})
        headings[_name(number)] = {"findings": kept, "summary": str(answer.get("summary") or ""),
                                   "rounds": len(result["rounds"]), "lines": len(lines)}
        if result["problems"]:
            problems[_name(number)] = result["problems"]
        if log:
            log(f"review {_name(number)}: {len(kept)} findings")
    counts = {k: sum(1 for h in headings.values() for f in h["findings"] if f["kind"] == k) for k in REVIEW_KINDS}
    return {"schema": "bie.brain.blind-review/1", "headings": headings, "counts": counts, "problems": problems,
            "usage": usage}


REVIEW_WORDS = {"wrong": "galat", "misleading": "galat samajh banayegi", "unclear": "10th wala nahi samjhega",
                "missing": "kitab ki baat chhooti", "outside_wrong": "kitab se bahar ki baat galat"}


def review_markdown(record: dict, *, title: str = "") -> str:
    """REVIEW.md: the blind reviewer's findings, heading by heading."""
    c = record["counts"]
    lines = [f"# Blind doosra reviewer · {title}", "",
             "Doosre dimaag ne har heading ki kitab aur script padhi (Claude ka review dekhe bina) aur sirf woh galtiyan "
             "likhi jo seekh bigaadti hain.", "",
             " · ".join(f"{REVIEW_WORDS[k]}: {c[k]}" for k in REVIEW_KINDS), ""]
    for name, h in record["headings"].items():
        lines += [f"## {name} ({len(h['findings'])})", "", h["summary"], ""]
        for f in h["findings"]:
            lines += [f"- **{REVIEW_WORDS[f['kind']]}** · {f['line']}: \"{f.get('says') or f['text'][:160]}\"",
                      f"  - {f.get('why', '')}" + (f" (kitab: {f['book']})" if f.get("book") else "")]
        lines.append("")
    if record.get("problems"):
        lines += ["## Jaanch ki dikkatein", ""] + [f"- {h}: {'; '.join(p)[:400]}" for h, p in record["problems"].items()]
    return "\n".join(lines) + "\n"
