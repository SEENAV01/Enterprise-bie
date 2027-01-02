"""A line held against the book's own text (bie/brain/saboot.py; Kaam 44 and 44b, 2 January 2027). The chapter is our own, of a village library; the reader's answers are written here."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT)]

from bie.brain import saboot  # noqa: E402

KITAAB = """The Village Library

Membership
The library was opened by Ravi in the old mill. Every member pays a fee of ten rupees at the counter. Books are kept on the upper floor, and newspapers are kept on the ground floor. The reading room is open in the morning. It is closed on Sundays.

Borrowing
A member may borrow two books at a time. A book that is returned late costs the member one rupee for each day. The fine does not depend on the size of the book. The more days a book is late, the greater is the fine.
There may be no fine if the book is returned on the same day. About 75 per cent of the books are in Hindi.

The lamp
Some members believed that the lamp on the staircase burns oil. This is not true. The lamp on the staircase glows when a person passes below it. Nobody has to press a switch. The lamp uses less current than the fan.

Exercises
State whether the following statements are true or false.
(i) The library is closed in the morning.
(ii) The fee is paid at the counter.
[Ans. (i) False (ii) True]
"""
ULTA = {"ulta": "haan", "haan": "ulta", "nahi likha": "nahi likha"}


def faisla(line, en, raay, shabd="", doosra=None, kitaab=KITAAB):
    """(what is asked, the verdict) for one line when the reader answers so, with these words of the book, and the other way round of its opposite (``doosra``: his second answer, when it is another)."""
    p = saboot.poochho([{"n": 1, "line": line, "en": en}], kitaab)
    row = p["rows"][0]
    words = shabd or row["jagah"][0]["vaakya"]
    answers = [{"n": 1, "seedha": {"faisla": raay, "saboot": words}, "ulta": {"faisla": doosra or ULTA[raay], "saboot": words}}] if row["bhejo"] else []
    return row, saboot.milao(p, answers, kitaab)[0]


class WrongWithoutAWordOfDenial(unittest.TestCase):
    """The book seldom says "not": it says what is so. Kaam 44 caught 7 of 24 such lines, for it asked for a sign of denial."""
    LINES = [("Library Meena ne kholi thi.", "The library was opened by Meena.", "The library was opened by Ravi in the old mill."),
             ("Kitaabein neeche wali manzil par rakhi hain.", "Books are kept on the ground floor.", "Books are kept on the upper floor, and newspapers are kept on the ground floor."),
             ("Kitaab jitni badi, fine utna zyada.", "The bigger the book, the greater the fine.", "The fine does not depend on the size of the book."),
             ("Har late kitaab par fine zaroor lagta hai.", "Every late book always brings a fine.", "There may be no fine if the book is returned on the same day."),
             ("Lamp fan se zyada current leta hai.", "The lamp uses more current than the fan.", "The lamp uses less current than the fan.")]

    def test_each_is_found_shown_and_judged_by_the_books_own_words(self):
        for line, en, shabd in self.LINES:
            row, got = faisla(line, en, "ulta", shabd)
            self.assertTrue(any(shabd in " ".join(j["passage"].split()) for j in row["jagah"]), line)
            self.assertEqual(got["faisla"], "galat", line)
            self.assertIn(shabd, got["saboot"])
            self.assertEqual(KITAAB[got["kahan"]:got["kahan"] + len(got["saboot"])], got["saboot"])

    def test_a_right_line_is_right(self):
        for line, en, shabd in (("Library Ravi ne kholi thi.", "The library was opened by Ravi.", "The library was opened by Ravi in the old mill."),
                                ("75 percent kitaabein Hindi mein hain.", "75 percent of the books are in Hindi.", "About 75 per cent of the books are in Hindi.")):      # one unit, written in two ways
            self.assertEqual(faisla(line, en, "haan", shabd)[1]["faisla"], "sahi", line)

    def test_what_the_chapter_does_not_speak_of_is_not_wrong(self):
        self.assertEqual(faisla("Gaon ka doctor raat ko aata hai.", "The doctor of the village comes at night.", "nahi likha")[1]["faisla"], "nahi likha")


class SentBack(unittest.TestCase):
    EN = ("Library Meena ne kholi thi.", "The library was opened by Meena.")

    def test_words_that_are_not_the_books_or_two_answers_that_do_not_agree(self):
        row, got = faisla(*self.EN, "ulta", "The library was opened by Ravi.")
        self.assertEqual((got["faisla"], got["rok"]), ("pata nahi", 1))
        got = faisla(*self.EN, "ulta", "The library was opened by Ravi in the old mill.", doosra="ulta")[1]
        self.assertEqual((got["faisla"], got["rok"]), ("pata nahi", 1))

    def test_a_view_that_the_book_denies_and_a_statement_of_an_exercise_prove_nothing(self):
        for line, en, shabd in (("Seedhi ka lamp tel se jalta hai.", "The lamp on the staircase burns oil.", "Some members believed that the lamp on the staircase burns oil."),
                                ("Library subah band rehti hai.", "The library is closed in the morning.", "(i) The library is closed in the morning.")):
            p = saboot.poochho([{"n": 1, "line": line, "en": en}], KITAAB)
            if p["rows"][0]["bhejo"] and any(shabd in " ".join(j["passage"].split()) for j in p["rows"][0]["jagah"]):
                got = saboot.milao(p, [{"n": 1, "seedha": {"faisla": "haan", "saboot": shabd}, "ulta": {"faisla": "ulta", "saboot": shabd}}], KITAAB)[0]
                self.assertEqual((got["faisla"], got["rok"]), ("pata nahi", 2), line)

    def test_a_term_with_assumed_in_it_is_nobodys_view_and_a_list_is_no_exercise(self):
        self.assertEqual(saboot._source_issue("The assumed mean can be any value.", following="However, a middle value is easier."), "")
        self.assertIn("raay", saboot._source_issue("People assumed that the lamp burns oil.", following="However, it runs on current."))
        self.assertEqual(saboot._source_issue("(ii) The fee is paid at the counter.", preceding="Two things are true of the fee.\n(i) It is ten rupees.\n"), "")
        self.assertIn("vikalp", saboot._source_issue("(ii) The fee is paid at the counter.", preceding="(i) The library is closed.\n", following="\n[Ans. (i) False (ii) True]"))


class ASaferQuestion(unittest.TestCase):
    def test_the_reader_is_shown_little_and_never_what_code_thinks(self):
        p = saboot.poochho([{"n": i, "line": a, "en": b} for i, (a, b, _) in enumerate(WrongWithoutAWordOfDenial.LINES, 1)], KITAAB)
        for row in p["rows"]:
            said = json.dumps(row["bhejo"], ensure_ascii=False)
            self.assertLess(len(said.split()), 300)
            self.assertNotIn("pata nahi", said)

    def test_from_files_as_a_job_would_call_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            at = lambda name: str(Path(tmp) / name)
            Path(at("k.txt")).write_text(KITAAB, encoding="utf-8")
            line, en, shabd = WrongWithoutAWordOfDenial.LINES[0]
            Path(at("l.json")).write_text(json.dumps([{"n": 1, "line": line, "en": en}]), encoding="utf-8")
            saboot.main(["poochho", at("l.json"), at("k.txt"), at("q.json")])
            Path(at("a.json")).write_text(json.dumps([{"n": 1, "seedha": {"faisla": "ulta", "saboot": shabd}, "ulta": {"faisla": "haan", "saboot": shabd}}]), encoding="utf-8")
            saboot.main(["milao", at("q.json"), at("a.json"), at("f.json")])
            self.assertEqual(json.loads(Path(at("f.json")).read_text(encoding="utf-8"))[0]["faisla"], "galat")


if __name__ == "__main__":
    unittest.main()
