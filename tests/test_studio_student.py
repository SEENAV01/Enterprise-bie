"""The AI student and the blind second reviewer (design v2, padav 2a; ``bie/brain/studio_student.py``)."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import studio_student as st  # noqa: E402
from tests.test_studio_naksha import chapter  # noqa: E402
from tests.test_studio_script import parts  # noqa: E402


def script():
    return {"chapter_title": "11. Photosynthesis", "parts": parts()}


class FakeClient:
    """Answers the student, the grader and the reviewer by the system prompt; ``student`` and ``grade`` are lists of
    replies (dicts) given in turn, ``review`` one reply for every heading."""

    def __init__(self, student=(), grade=(), review=None):
        self.student, self.grade, self.review = list(student), list(grade), review
        self.calls = []

    def chat(self, *, model, messages, schema=None):
        system = messages[0]["content"]
        self.calls.append({"system": system[:40], "user": messages[1]["content"], "turns": len(messages)})
        if "just watched" in system:
            reply = self.student.pop(0) if self.student else {"answers": []}
            asked = json.loads(messages[1]["content"].split("The questions:\n", 1)[1])
            if callable(reply):
                reply = reply(asked, messages)
        elif "grading" in system:
            reply = self.grade.pop(0) if self.grade else {"grades": []}
            if callable(reply):
                reply = reply(messages)
        else:
            reply = self.review(messages) if callable(self.review) else (self.review or {"findings": [], "summary": ""})
        return {"content": json.dumps(reply, ensure_ascii=False), "usage": {"input_tokens": 10, "output_tokens": 5}}


class Index(unittest.TestCase):
    def test_every_line_gets_an_id_of_its_point_and_place(self):
        lines = st.line_index(script())
        self.assertEqual(lines["11.6-k1.3"]["text"], "Electrons PS II se PS I ki taraf move karte hain, ek line mein.")
        self.assertEqual(lines["11.6-k1.3"]["heading"], "11.6")
        self.assertEqual(lines["11.6-k1.3"]["point"], "11.6-k1")

    def test_items_map_to_the_points_that_teach_them(self):
        self.assertEqual(st.taught_by(script())["p001-i3"], [("11.6", "11.6-k1")])


class Quiz(unittest.TestCase):
    def test_one_book_question_per_item_and_the_exercises(self):
        q = st.quiz(chapter(), script())
        items = [x["item"] for x in q if x["kind"] == "understanding"]
        self.assertIn("p001-i3", items)
        self.assertEqual(len(items), len(set(items)))
        self.assertEqual([x["item"] for x in q if x["kind"] == "exercise"], ["p002-i4"])
        first = next(x for x in q if x["item"] == "p001-i3")
        self.assertEqual((first["heading"], first["taught"], first["answer"]), ("11.6", True, "Because."))
        label = next(x for x in q if x["item"] == "p002-i5")
        self.assertEqual(label["item_kind"], "diagram")

    def test_only_book_based_questions_are_asked(self):
        c = chapter()
        c["items"]["p001-i3"]["teacher_understanding"][0]["basis"] = "outside"
        self.assertNotIn("p001-i3", [x["item"] for x in st.quiz(c, script())])

    def test_an_item_no_point_teaches_stays_with_its_heading_and_is_marked(self):
        s = script()
        for part in s["parts"]:
            for p in part["points"]:
                p["teaches"] = [i for i in p.get("teaches") or [] if i != "p001-i4"]
        row = next(x for x in st.quiz(chapter(), s) if x["item"] == "p001-i4")
        self.assertEqual((row["heading"], row["taught"]), ("11.6", False))

    def test_wanted_headings_by_number_or_film_id_and_no_exercises(self):
        for wanted in (["11.6"], ["h11-6"]):
            q = st.quiz(chapter(), script(), wanted)
            self.assertEqual({x["book_heading"] for x in q}, {"11.6"})
            self.assertFalse([x for x in q if x["kind"] == "exercise"])


class StudentChecks(unittest.TestCase):
    def setUp(self):
        self.lines = st.line_index(script())
        self.q = [{"id": "q001"}, {"id": "q002"}]

    def test_every_question_once(self):
        found = st.student_problems({"answers": [{"id": "q001", "found": False, "answer": "", "lines": []}]},
                                    self.q, self.lines)
        self.assertTrue(any("no answer for q002" in p for p in found))

    def test_found_needs_lines_and_not_found_needs_empty(self):
        found = st.student_problems({"answers": [
            {"id": "q001", "found": True, "answer": "Electrons move.", "lines": []},
            {"id": "q002", "found": False, "answer": "something", "lines": []}]}, self.q, self.lines)
        self.assertTrue(any(p.startswith("q001: found is true") for p in found))
        self.assertTrue(any(p.startswith("q002: found is false") for p in found))

    def test_cited_lines_must_exist(self):
        found = st.student_problems({"answers": [
            {"id": "q001", "found": True, "answer": "Electrons PS II se PS I", "lines": ["11.6-k1.99"]},
            {"id": "q002", "found": False, "answer": "", "lines": []}]}, self.q, self.lines)
        self.assertTrue(any("11.6-k1.99 are not ids" in p for p in found))

    def test_an_answer_from_its_own_knowledge_is_sent_back(self):
        found = st.student_problems({"answers": [
            {"id": "q001", "found": True, "answer": "Plastocyanin carries electrons through cytochrome complex.",
             "lines": ["11.6-k1.3"]},
            {"id": "q002", "found": False, "answer": "", "lines": []}]}, self.q, self.lines)
        self.assertTrue(any(p.startswith("q001: these words of your answer are not in the lines") for p in found))

    def test_an_answer_in_the_lines_words_passes(self):
        found = st.student_problems({"answers": [
            {"id": "q001", "found": True, "answer": "Electrons PS II se PS I ki taraf move karte hain.",
             "lines": ["11.6-k1.3"]},
            {"id": "q002", "found": False, "answer": "", "lines": []}]}, self.q, self.lines)
        self.assertEqual(found, [])

    def test_grounding_share(self):
        share, loose = st.grounding("Electrons move towards photosystem quickly", ["Electrons move karte hain"])
        self.assertLess(share, st.GROUNDED)
        self.assertIn("photosystem", loose)
        self.assertEqual(st.grounding("Haan", [])[0], 1.0)       # too short to measure


class Kinds(unittest.TestCase):
    def test_each_result_makes_its_finding(self):
        q = {"taught": True}
        self.assertEqual(st.kind_of(q, {"found": False}, {}), "not_found")
        self.assertEqual(st.kind_of({"taught": False}, {"found": False}, {}), "not_taught")
        self.assertEqual(st.kind_of(q, {"found": True}, {"verdict": "wrong", "lines_wrong": True}), "script_wrong")
        self.assertEqual(st.kind_of(q, {"found": True}, {"verdict": "wrong", "lines_wrong": False}), "unclear")
        self.assertEqual(st.kind_of(q, {"found": True}, {"verdict": "partly"}), "incomplete")
        self.assertEqual(st.kind_of(q, {"found": True}, {"verdict": "right"}), "")


def _answer_all(asked, messages):
    """The student: the PS II question from line 11.6-k1.3, everything else not found."""
    out = []
    for a in asked:
        if a["question"] == "Why?" and "11.6-k1.3" in messages[1]["content"] and not out:
            out.append({"id": a["id"], "found": True, "answer": "Electrons PS II se PS I ki taraf move karte hain.",
                        "lines": ["11.6-k1.3"]})
        else:
            out.append({"id": a["id"], "found": False, "answer": "", "lines": []})
    return {"answers": out}


class StudentRun(unittest.TestCase):
    def test_a_loose_answer_goes_back_once_then_the_grader_judges(self):
        loose = {"answers": None}

        def first(asked, messages):
            reply = _answer_all(asked, messages)
            reply["answers"][0]["answer"] = "Plastocyanin carries electrons through cytochrome complex."
            loose["answers"] = reply
            return reply

        client = FakeClient(student=[first, _answer_all],
                            grade=[lambda m: {"grades": [{"id": json.loads(m[1]["content"].split("\n", 1)[1])[0]["id"],
                                                          "verdict": "wrong", "missing_part": "the cause",
                                                          "lines_wrong": False, "why": "no reason given"}]}])
        record = st.student(client, "fake", chapter(), script(), ["11.6"], course="Class 11 Biology")
        self.assertEqual(record["rounds"]["11.6"], 2)
        rows = {r["id"]: r for r in record["rows"]}
        found = [r for r in rows.values() if r["lines"]]
        self.assertEqual(len(found), 1)
        self.assertEqual((found[0]["verdict"], found[0]["finding"]), ("wrong", "unclear"))
        self.assertEqual(found[0]["points"], ["11.6-k1"])
        missing = [r for r in rows.values() if not r["lines"]]
        self.assertTrue(missing and all(r["verdict"] == "missing" and r["finding"] == "not_found" for r in missing))
        self.assertEqual(record["score"]["chapter"]["wrong"], 1)
        self.assertEqual(record["problems"], {})

    def test_the_student_sees_only_its_headings_lines_and_never_the_book(self):
        client = FakeClient(student=[_answer_all], grade=[{"grades": []}, {"grades": []}])
        st.student(client, "fake", chapter(), script(), ["11.6"])
        shown = client.calls[0]["user"]
        self.assertIn("11.6-k1.3", shown)
        self.assertNotIn("11.6.1-k2", shown)
        self.assertNotIn("Electrons move from PS II to PS I.", shown)      # the book item's own words

    def test_the_exercises_see_the_whole_script_and_the_grader_the_book(self):
        def exercise(asked, messages):
            return {"answers": [{"id": a["id"], "found": True, "answer": "Electrons PS II se PS I ki taraf move karte hain.",
                                 "lines": ["11.6-k1.3"]} if a["question"].startswith("1. Explain") else
                                {"id": a["id"], "found": False, "answer": "", "lines": []} for a in asked]}

        replies = [exercise] * 6
        grades = [lambda m: {"grades": [{"id": r["id"], "verdict": "partly", "missing_part": "", "lines_wrong": False,
                                         "why": ""} for r in json.loads(m[1]["content"].split("\n", 1)[1]
                                                                         .split("\n\nThe book's text")[0])]}] * 6
        client = FakeClient(student=replies, grade=grades)
        record = st.student(client, "fake", chapter(), script())
        ex = next(r for r in record["rows"] if r["kind"] == "exercise")
        self.assertEqual((ex["verdict"], ex["finding"]), ("partly", "incomplete"))
        grader = [c for c in client.calls if c["system"].startswith("You are a strict")]
        self.assertTrue(any("The book's text" in c["user"] for c in grader))
        self.assertIn("Exercises", record["score"]["headings"])

    def test_the_markdown_names_each_gap_with_its_point(self):
        client = FakeClient(student=[_answer_all], grade=[{"grades": []}])
        record = st.student(client, "fake", chapter(), script(), ["11.6"])
        text = st.student_markdown(record, title="Ch 11")
        self.assertIn("AI vidyarthi · Ch 11", text)
        self.assertIn("padhaya, par script padhkar mila nahi", text)


def _lines(rows):
    """A lines index from (id, heading, text) rows; a line's point is its id up to the last dot."""
    return {lid: {"text": text, "point": lid.rsplit(".", 1)[0], "heading": heading} for lid, heading, text in rows}


class CodeAfterTheStudent(unittest.TestCase):
    """Seekh from st1 (chapter 11): the student's gaps are mostly parts it dropped, and a few questions need the book."""

    def test_questions_that_need_the_book_page_are_found(self):
        for q in ("What is the answer?", "Why does the book ask this immediately after describing photosynthesis?",
                  "Why does this question lead into the graphs?", "At what accounting scale is the following table read?",
                  "Why does the text pause to ask about the gradient?"):
            self.assertTrue(st.context_free(q), q)
        for q in ("What does the page say about RuBisCO?", "How is CO₂ availability changed?", "What is the answer of "
                  "the plant to high light?"):
            self.assertFalse(st.context_free(q), q)

    def test_the_quiz_skips_them_and_says_so(self):
        c = chapter()
        c["items"]["p001-i3"]["teacher_understanding"][0]["question"] = "What is the answer?"
        skipped = []
        q = st.quiz(c, script(), skipped=skipped)
        self.assertNotIn("p001-i3", [x["item"] for x in q])
        self.assertEqual([x["item"] for x in skipped], ["p001-i3"])
        self.assertEqual(st.quiz(c, script()), q)                 # the list is optional

    def test_terms_keep_acronyms_formulas_and_numbers(self):
        self.assertEqual(st.terms("2 ATP and 2 NADPH per CO₂ fixed; RuBP is regenerated"),
                         {"2", "atp", "nadph", "co2", "fixed", "rubp", "regenerated"})
        self.assertNotIn("page", st.terms("The page describes"))

    def test_a_gap_the_heading_says_is_in_script(self):
        lines = _lines([("11.7.2-k4.1", "11.7.2", "Har CO₂ par is kadam mein 2 ATP aur 2 NADPH lagte hain."),
                        ("11.7.2-k5.1", "11.7.2", "RuBP phir se banta hai; har CO₂ par ek ATP."),
                        ("11.8-k1.1", "11.8", "C₄ paudhon mein PEP pehle CO₂ pakadta hai.")])
        row = {"heading": "11.7.2", "missing_part": "For each CO₂ fixed, two ATP and two NADPH are used.",
               "book_answer": ""}
        found = st.in_script(row, lines)
        self.assertEqual((found["code_check"], found["point"]), ("in_script", "11.7.2-k4"))

    def test_a_gap_only_another_heading_holds_is_not_in_script(self):
        lines = _lines([("11.7.2-k4.1", "11.7.2", "Calvin cycle teen kadam mein chalta hai."),
                        ("11.8-k1.1", "11.8", "C₄ paudhon mein PEP carboxylase pehle CO₂ pakadta hai, mesophyll mein.")])
        row = {"heading": "11.7.2", "missing_part": "PEP carboxylase fixes CO₂ first in the mesophyll.",
               "book_answer": ""}
        self.assertEqual(st.in_script(row, lines)["code_check"], "not_found_by_code")
        row["heading"] = "exercises"                              # an exercise reads the whole script
        self.assertEqual(st.in_script(row, lines)["code_check"], "in_script")

    def test_hinglish_words_count_for_english_terms(self):
        lines = _lines([("11.2-k8.1", "11.2", "Bacteria sabse zyada neeli aur laal roshni wale hisson par jama hue."),
                        ("11.2-k9.1", "11.2", "Engelmann ne prism se roshni todi.")])
        row = {"heading": "11.2", "missing_part": "Bacteria gathered in blue and red light.", "book_answer": ""}
        self.assertEqual(st.in_script(row, lines)["point"], "11.2-k8")

    def test_too_few_terms_tell_nothing(self):
        lines = _lines([("11.2-k8.1", "11.2", "Bacteria jama hue.")])
        self.assertEqual(st.in_script({"heading": "11.2", "missing_part": "the rest", "book_answer": ""},
                                      lines)["code_check"], "unknown")

    def test_the_run_marks_each_gap_counts_them_and_lists_the_skipped(self):
        c = chapter()
        c["items"]["p001-i4"]["teacher_understanding"][0]["question"] = "What is the answer?"
        partly = {"grades": [{"id": "q001", "verdict": "partly", "missing_part": "Electrons move from PS II to PS I.",
                              "lines_wrong": False, "why": "Half."}]}
        client = FakeClient(student=[_answer_all], grade=[partly])
        record = st.student(client, "fake", c, script(), ["11.6"])
        self.assertEqual([x["item"] for x in record["skipped"]], ["p001-i4"])
        gaps = [r for r in record["rows"] if r["finding"]]
        self.assertTrue(gaps and all("code" in r for r in gaps))
        self.assertEqual(sum(record["score"]["code_check"].values()), len(gaps))
        text = st.student_markdown(record, title="Ch 11")
        self.assertIn("Code ki jaanch", text)
        self.assertIn("Bina kitaab ke samajh na aane wale sawaal", text)

    def test_the_student_is_told_to_answer_every_part(self):
        self.assertIn("answer every part", st.STUDENT_RULES)


class Reviewer(unittest.TestCase):
    def setUp(self):
        self.lines = {k: v for k, v in st.line_index(script()).items() if v["heading"] == "11.6"}
        self.ids = {"p001-i3", "p001-i4"}

    def test_a_finding_quotes_its_line_exactly(self):
        bad = st.review_problems({"findings": [{"line": "11.6-k1.3", "kind": "wrong", "says": "Electrons go to PS III",
                                                "why": "x", "book": ""}], "summary": ""}, self.lines, self.ids)
        self.assertTrue(any("must copy the words of line 11.6-k1.3" in p for p in bad))
        good = st.review_problems({"findings": [{"line": "11.6-k1.3", "kind": "misleading",
                                                 "says": "PS II se PS I ki taraf move karte hain", "why": "x",
                                                 "book": "p001-i3"}], "summary": ""}, self.lines, self.ids)
        self.assertEqual(good, [])

    def test_line_ids_kinds_and_book_ids_are_checked(self):
        bad = st.review_problems({"findings": [{"line": "9-k1.1", "kind": "taste", "says": "", "why": "",
                                                "book": "p999-i1"}], "summary": ""}, self.lines, self.ids)
        text = " ".join(bad)
        for part in ("not an id of the heading's lines", "kind must be one of", "say why", "p999-i1 is not an item id"):
            self.assertIn(part, text)

    def test_a_missing_idea_needs_no_quote(self):
        ok = st.review_problems({"findings": [{"line": "11.6-k1.4", "kind": "missing", "says": "", "why": "x",
                                               "book": "p001-i4"}], "summary": ""}, self.lines, self.ids)
        self.assertEqual(ok, [])

    def test_the_reviewer_sees_book_items_and_lines_per_heading(self):
        def answer(messages):
            if "Heading 11.6:" in messages[1]["content"]:
                return {"findings": [{"line": "11.6-k1.3", "kind": "unclear", "says": "ek line mein",
                                      "why": "a line of what?", "book": ""}], "summary": "one unclear line"}
            return {"findings": [], "summary": "fine"}

        client = FakeClient(review=answer)
        record = st.review(client, "fake", chapter(), script(), ["11.6", "11.6.1"])
        self.assertEqual(record["counts"]["unclear"], 1)
        self.assertEqual(record["headings"]["11.6"]["findings"][0]["point"], "11.6-k1")
        self.assertIn("Electrons move from PS II to PS I.", client.calls[0]["user"])
        text = st.review_markdown(record, title="Ch 11")
        self.assertIn("10th wala nahi samjhega", text)


class Jobs(unittest.TestCase):
    def test_the_job_needs_a_script_run(self):
        import codex_vm
        base = {"job": codex_vm.JOB_SCHEMA, "id": "st1-ch11", "section": "studio", "stage": "student"}
        with self.assertRaises(codex_vm.JobError):
            codex_vm.validate(dict(base))
        ok = codex_vm.validate(dict(base, from_run="https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/x/runs/a",
                                    chapter_map="https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/x/runs/b"))
        self.assertEqual(ok["stage"], "student")
        with self.assertRaises(codex_vm.JobError):
            codex_vm.validate(dict(base, stage="reviewer", maker="claude",
                                   from_run="https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/x/runs/a"))

    def test_the_studio_stage_writes_its_page(self):
        import vm_studio
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / "run"
            run.mkdir()
            (run / "script.json").write_text(json.dumps(script()), encoding="utf-8")
            (run / "chapter_map.json").write_text(json.dumps(chapter()), encoding="utf-8")
            out = Path(tmp) / "out"
            for stage, page in (("student", "STUDENT.md"), ("reviewer", "REVIEW.md")):
                args = vm_studio.argparse.Namespace(stage=stage, from_run=str(run), chapter_map="", videos="h11-6",
                                                    course="Class 11", out=str(out / stage), source="", pages="",
                                                    max_rounds=2, model="", language="Hinglish")
                summary = vm_studio.run(args, client=FakeClient(student=[_answer_all], grade=[{"grades": []}]))
                self.assertIsNone(summary["error"], summary)
                self.assertTrue((out / stage / page).exists())
            self.assertIn("score", json.loads((out / "student" / "SUMMARY.json").read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
