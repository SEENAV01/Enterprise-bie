"""Padav 5's imtihaan: the reviewer's fixes of job cf5t as questions on a film form (bie/brain/imtihaan.py)."""
from __future__ import annotations

import gzip
import json
import unittest
from pathlib import Path

from bie.brain import chhaya_film, imtihaan

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "fixtures" / "imtihaan"

# The share of cf5t's scored questions BIE's own code form passes today. It only ever goes up: a rule that makes the
# code answer one more of the reviewer's fixes raises it in the same change (padav 5, check 1 wanted 18 of 33; kadam 1b
# answers all 33).
CODE_FLOOR = 33
# cf5s's review (the same heading, cf5's poorer maps: no painted things, no face voices, no turbine part): the form rules
# answer 33 of its 36 scored questions; the three left need the picture's naksha (padav 5, kadam 2).
CF5S_FLOOR = 33
# cf5r's review (cf5's maps as its own review left them, with the dam's turbine cut): 41 of 41.
CF5R_FLOOR = 41


def run_inputs(run: str) -> dict:
    with gzip.open(FIX / f"{run}.json.gz", "rt", encoding="utf-8") as f:
        return json.load(f)


def code_form(data: dict) -> dict:
    film, _ = chhaya_film.write(data["chhaya"], data["maps"], data["lines"], flips=data["flips"], states=data["states"])
    return film


class TheQuestions(unittest.TestCase):
    def test_every_question_is_well_formed(self):
        data = imtihaan.load("cf5t")
        ids = [q["id"] for q in data["questions"]]
        self.assertEqual(len(ids), len(set(ids)))
        for q in data["questions"]:
            self.assertIn(q["kism"], imtihaan.SCORED + ("map",), q["id"])
            self.assertTrue(1 <= q["line"] <= 48, q["id"])
            self.assertTrue(q["why"], q["id"])
            if q["kism"] != "map":
                self.assertTrue(q["checks"], q["id"])
        self.assertEqual(sum(q["kism"] != "map" for q in data["questions"]), 33)
        cf5s = imtihaan.load("cf5s")["questions"]
        self.assertEqual(len({q["id"] for q in cf5s}), len(cf5s))
        self.assertEqual(sum(q["kism"] in imtihaan.SCORED for q in cf5s), 36)
        self.assertEqual(sum(q["kism"] == "takraar" for q in cf5s), 5)     # where the two reviewers disagree


class TheCfFiveT(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = run_inputs("cf5t")
        cls.questions = imtihaan.load("cf5t")["questions"]

    def test_the_reviewed_form_answers_every_question(self):
        res = imtihaan.ask(self.data["reviewed"], self.data["maps"], self.questions)
        self.assertEqual(res["score"], [33, 33], res["failed"])

    def test_the_code_form_never_falls_below_its_floor(self):
        res = imtihaan.ask(code_form(self.data), self.data["maps"], self.questions)
        self.assertGreaterEqual(res["score"][0], CODE_FLOOR, res["failed"])
        self.assertEqual(res["score"][1], 33)


class TheCfFiveS(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = run_inputs("cf5s")
        cls.questions = imtihaan.load("cf5s")["questions"]

    def test_the_reviewed_form_answers_every_question(self):
        res = imtihaan.ask(self.data["reviewed"], self.data["maps"], self.questions)
        self.assertEqual(res["score"], [36, 36], res["failed"])
        self.assertEqual(res["by_kism"]["takraar"], [5, 5])

    def test_the_code_form_never_falls_below_its_floor(self):
        res = imtihaan.ask(code_form(self.data), self.data["maps"], self.questions)
        self.assertGreaterEqual(res["score"][0], CF5S_FLOOR, res["failed"])
        # the questions where cf5s's reviewer contradicts cf5t's: the code follows cf5t's, so it answers none of them
        self.assertEqual(res["by_kism"]["takraar"], [0, 5])


class TheCfFiveR(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = run_inputs("cf5r")
        cls.questions = imtihaan.load("cf5r")["questions"]

    def test_the_reviewed_form_answers_every_question(self):
        res = imtihaan.ask(self.data["reviewed"], self.data["maps"], self.questions)
        self.assertEqual(res["score"], [41, 41], res["failed"])
        self.assertEqual(res["by_kism"]["takraar"], [3, 3])

    def test_the_code_form_never_falls_below_its_floor(self):
        res = imtihaan.ask(code_form(self.data), self.data["maps"], self.questions)
        self.assertGreaterEqual(res["score"][0], CF5R_FLOOR, res["failed"])


def one_line(sentence: dict, place: str = "p") -> dict:
    base = {"roman": "", "pins": [], "moves": [], "reacts": [], "acts": [], "words": [], "sketch": [], "unsketch": [],
            "effects": []}
    return {"shots": [{"id": "S1", "place": place, "sentences": [dict(base, **sentence)]}]}


class TheChecks(unittest.TestCase):
    maps = {"worlds": {"p": {"at": {"ADP": [80, 60], "P700": [40, 50], "kadi": [[20, 20], [30, 40]]},
                             "people": [{"face": [50, 30]}], "parts": [{"id": "m", "box": [10, 10, 30, 30]}]}}}

    def test_a_mark_sits_on_what_it_judges(self):
        on_claim = one_line({"sketch": [{"id": "x", "kind": "icon", "icon": "x", "points": [[60, 55]], "size": 6}]})
        on_adp = one_line({"sketch": [{"id": "x", "kind": "icon", "icon": "x", "points": [[80, 61]], "size": 6}]})
        c = {"kind": "mark_on", "what": ["icon:x"], "on": ["at:P700", "at:ADP"], "within": 6, "not_on": ["at:ADP"]}
        self.assertTrue(imtihaan.check(on_claim, self.maps, 1, c)[0])
        self.assertFalse(imtihaan.check(on_adp, self.maps, 1, c)[0])

    def test_big_words_keep_off_a_face(self):
        c = {"kind": "clear_of", "what": ["words"], "of": ["faces"]}
        over = one_line({"words": [{"text": "HYPOTHESIS", "do": "show", "x": 50, "y": 26}]})
        above = one_line({"words": [{"text": "HYPOTHESIS", "do": "show", "x": 50, "y": 8}]})
        self.assertFalse(imtihaan.check(over, self.maps, 1, c)[0])
        self.assertTrue(imtihaan.check(above, self.maps, 1, c)[0])

    def test_a_lens_moving_across_a_face_covers_it(self):
        c = {"kind": "clear_of", "what": ["lens"], "of": ["faces"]}
        across = one_line({"sketch": [{"id": "l", "kind": "lens", "points": [[50, 60], [50, 5]]}]})
        beside = one_line({"sketch": [{"id": "l", "kind": "lens", "points": [[70, 60], [70, 5]]}]})
        self.assertFalse(imtihaan.check(across, self.maps, 1, c)[0])
        self.assertTrue(imtihaan.check(beside, self.maps, 1, c)[0])

    def test_an_arrow_must_not_end_on_a_carrier(self):
        c = {"kind": "path_clear", "only": ["kadi"], "away": 5}
        onto = one_line({"sketch": [{"id": "a", "kind": "arrow", "points": [[60, 40], [31, 41]]}]})
        clear = one_line({"sketch": [{"id": "a", "kind": "arrow", "points": [[60, 40], [75, 30]]}]})
        self.assertFalse(imtihaan.check(onto, self.maps, 1, c)[0])
        self.assertTrue(imtihaan.check(clear, self.maps, 1, c)[0])

    def test_a_still_line_and_a_kept_meeting(self):
        still = one_line({})
        made = one_line({"reacts": [{"inputs": [], "outputs": [{"what": "ATP"}], "leave": 0}]})
        self.assertFalse(imtihaan.check(still, self.maps, 1, {"kind": "alive", "events": 1})[0])
        self.assertTrue(imtihaan.check(made, self.maps, 1, {"kind": "alive", "events": 1})[0])
        self.assertTrue(imtihaan.check(made, self.maps, 1, {"kind": "kept", "thing": "ATP"})[0])

    def test_one_id_may_name_an_arrow_and_its_question_mark(self):
        film = one_line({"sketch": [{"id": "t", "kind": "arrow", "points": [[80, 20], [40, 40]]},
                                    {"id": "t", "kind": "text", "text": "?", "points": [[60, 12]]}]})
        self.assertEqual(imtihaan._point(film, self.maps, 1, "mid:sketch:t"), [(60.0, 30.0)])


if __name__ == "__main__":
    unittest.main()
