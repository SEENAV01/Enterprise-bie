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
# job k6 (11.6.3b, the review off): no reviewer, so its questions are Claude's own viewing and Navin's 3 of 10 (filling,
# counting, places in order, the road never taken, sizes, what stands on stale); the film made by code passed 0 of 17,
# kadam 7's verbs answer all 17.
K6_FLOOR = 17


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


class TheKSix(unittest.TestCase):
    """11.6.3b with the review off (job k6): the questions from Claude's viewing and Navin's verdict."""

    @classmethod
    def setUpClass(cls):
        cls.data = run_inputs("k6")
        cls.questions = imtihaan.load("k6")["questions"]

    def test_every_question_is_scored_and_names_its_line(self):
        self.assertEqual(len(self.questions), 17)
        self.assertEqual(len({q["id"] for q in self.questions}), 17)
        for q in self.questions:
            self.assertIn(q["kism"], imtihaan.SCORED, q["id"])
            self.assertTrue(1 <= q["line"] <= 40 and q["checks"] and q["why"], q["id"])

    def test_the_code_form_never_falls_below_its_floor(self):
        res = imtihaan.ask(code_form(self.data), self.data["maps"], self.questions)
        self.assertGreaterEqual(res["score"][0], K6_FLOOR, res["failed"])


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

    def test_things_that_gather_stay_inside_their_place(self):
        maps = {"worlds": {"p": {"at": {"Lumen": [50, 70], "Stroma": [50, 15]}}}}
        inside = one_line({"moves": [{"what": "H+", "points": [[30, 60], [50 + dx, 70]], "count": 1, "stay": True}
                                     for dx in (-3, 0, 3, 5)]})
        outside = one_line({"moves": [{"what": "H+", "points": [[30, 60], [50, 30]], "count": 1}]})
        c = {"kind": "gather", "thing": "H⁺", "into": "at:Lumen@10", "min": 4}
        self.assertTrue(imtihaan.check(inside, maps, 1, c)[0])
        self.assertFalse(imtihaan.check(outside, maps, 1, c)[0])

    def test_beads_count_and_places_marked_in_order(self):
        maps = {"worlds": {"p": {"at": {"A": [20, 40], "B": [50, 40]}}}}
        counted = one_line({"count": {"x": 50, "y": 60, "groups": [{"n": 4, "label": "H⁺", "colour": "gold"},
                                                                   {"n": 4, "label": "H⁺", "colour": "gold"}], "then": []}})
        self.assertTrue(imtihaan.check(counted, maps, 1, {"kind": "beads", "min": 8, "groups": 2})[0])
        self.assertFalse(imtihaan.check(one_line({}), maps, 1, {"kind": "beads", "min": 1})[0])
        marked = one_line({"sketch": [{"id": "jagah1-1", "kind": "ring", "points": [[20, 40], [24, 40]]},
                                      {"id": "jagah1-1n", "kind": "text", "text": "1", "points": [[25, 35]]},
                                      {"id": "jagah1-2", "kind": "ring", "points": [[50, 40], [54, 40]]},
                                      {"id": "jagah1-2n", "kind": "text", "text": "2", "points": [[55, 35]]}]})
        c = {"kind": "marks", "at": ["at:A", "at:B"], "numbered": True}
        self.assertTrue(imtihaan.check(marked, maps, 1, c)[0])
        self.assertFalse(imtihaan.check(marked, maps, 1, dict(c, at=["at:B", "at:A"]))[0])   # the numbers in order

    def test_the_road_never_taken_is_drawn_and_crossed(self):
        maps = {"worlds": {"p": {"at": {"Stroma": [20, 15], "Lumen": [40, 75]}}}}
        crossed = one_line({"sketch": [{"id": "r", "kind": "arrow", "points": [[20, 15], [40, 75]]},
                                       {"id": "x", "kind": "icon", "icon": "x", "points": [[30, 45]]}]})
        nowhere = one_line({"sketch": [{"id": "x", "kind": "icon", "icon": "x", "points": [[70, 30]]}]})
        c = {"kind": "cross_on", "from": "at:Stroma", "to": "at:Lumen"}
        self.assertTrue(imtihaan.check(crossed, maps, 1, c)[0])
        self.assertFalse(imtihaan.check(nowhere, maps, 1, c)[0])

    def test_one_id_may_name_an_arrow_and_its_question_mark(self):
        film = one_line({"sketch": [{"id": "t", "kind": "arrow", "points": [[80, 20], [40, 40]]},
                                    {"id": "t", "kind": "text", "text": "?", "points": [[60, 12]]}]})
        self.assertEqual(imtihaan._point(film, self.maps, 1, "mid:sketch:t"), [(60.0, 30.0)])


K7_FLOOR = 29        # job k7's questions (Claude's line-by-line review): the code before kadam 8 answered 1 of 29


class TheKSeven(unittest.TestCase):
    """11.6.3b again (job k7, review off): the questions from Claude's line-by-line review and Navin's 3 of 10."""

    @classmethod
    def setUpClass(cls):
        cls.data = run_inputs("k7")
        cls.questions = imtihaan.load("k7")["questions"]

    def test_every_question_names_its_line_and_review_cause(self):
        self.assertEqual(len(self.questions), 30)
        self.assertEqual(len({q["id"] for q in self.questions}), 30)
        for q in self.questions:
            self.assertTrue(1 <= q["line"] <= 40 and q["checks"] and q["why"], q["id"])
            self.assertTrue(q["kism"] in imtihaan.SCORED or q["kism"] == "map", q["id"])

    def test_the_code_form_never_falls_below_its_floor(self):
        res = imtihaan.ask(code_form(self.data), self.data["maps"], self.questions)
        self.assertGreaterEqual(res["score"][0], K7_FLOOR, res["failed"])


class TheAreaChecks(unittest.TestCase):
    maps = {"worlds": {"p": {"at": {"Lumen": [50, 70], "reaction centre": [30, 40]},
                             "areas": {"Lumen": {"poly": [[10, 60], [90, 60], [90, 80], [10, 80]], "share": 16}}}}}

    def test_ends_in_counts_trips_ending_inside_the_area(self):
        f = one_line({"moves": [{"what": "H+", "points": [[50, 40], [50, 70]]}, {"what": "H+", "points": [[50, 40], [50, 50]]}]})
        self.assertFalse(imtihaan.check(f, self.maps, 1, {"kind": "ends_in", "thing": "H+", "area": "Lumen", "min": 1})[0])
        self.assertTrue(imtihaan.check(f, self.maps, 1, {"kind": "ends_in", "thing": "H+", "area": "Lumen", "min": 1,
                                                         "leave_out": 1})[0])

    def test_a_split_inside_and_one_outside(self):
        inside = one_line({"reacts": [{"at": [40, 70], "outputs": [{"what": "H", "to": [30, 72]}]}]})
        outside = one_line({"reacts": [{"at": [40, 30], "outputs": [{"what": "H", "to": [30, 72]}]}]})
        self.assertTrue(imtihaan.check(inside, self.maps, 1, {"kind": "react_in", "area": "Lumen"})[0])
        self.assertFalse(imtihaan.check(outside, self.maps, 1, {"kind": "react_in", "area": "Lumen"})[0])

    def test_lit_light_arrow_and_hush(self):
        lit = one_line({"sketch": [{"id": "a", "kind": "area", "points": [[10, 60], [90, 60], [90, 80], [10, 80]]}],
                        "moves": [{"what": "light", "points": [[32, 2], [30, 38]]}],
                        "hush": True})
        self.assertTrue(imtihaan.check(lit, self.maps, 1, {"kind": "lit", "area": "Lumen"})[0])
        self.assertTrue(imtihaan.check(lit, self.maps, 1, {"kind": "falls_on", "to": "at:reaction centre"})[0])
        self.assertTrue(imtihaan.check(lit, self.maps, 1, {"kind": "hush"})[0])
        self.assertFalse(imtihaan.check(lit, self.maps, 1, {"kind": "plays"})[0])
        up = one_line({"moves": [{"what": "light", "points": [[30, 38], [30, 2]]}],
                       "sketch": [{"id": "t", "kind": "arrow", "points": [[30, 40], [30, 70]]}]})
        self.assertFalse(imtihaan.check(up, self.maps, 1, {"kind": "falls_on", "to": "at:reaction centre"})[0])
        self.assertTrue(imtihaan.check(up, self.maps, 1, {"kind": "arrow_into", "area": "Lumen"})[0])


    def test_words_on_things_crowds_and_tables(self):
        f = one_line({"sketch": [{"id": "w", "kind": "text", "text": "INTER", "points": [[50, 70]]},
                                 {"id": "v", "kind": "text", "text": "SPACE", "points": [[50, 30]]},
                                 {"id": "x", "kind": "text", "text": "ACTIVATION", "points": [[32, 30]]}],
                      "moves": [{"what": "e-", "label": "TRANSPORT", "points": [[20, 40], [30, 40]]},
                                {"what": "H+", "loop": True, "count": 8, "points": [[40, 65], [60, 75], [40, 65]]}]})
        self.assertTrue(imtihaan.check(f, self.maps, 1, {"kind": "text_in", "text": "INTER", "area": "Lumen"})[0])
        self.assertFalse(imtihaan.check(f, self.maps, 1, {"kind": "text_in", "text": "SPACE", "area": "Lumen"})[0])
        self.assertTrue(imtihaan.check(f, self.maps, 1, {"kind": "rides", "thing": "e-", "text": "TRANSPORT"})[0])
        self.assertTrue(imtihaan.check(f, self.maps, 1, {"kind": "on_mover", "thing": "e-", "text": "ACTIVATION"})[0])
        self.assertFalse(imtihaan.check(f, self.maps, 1, {"kind": "on_mover", "thing": "e-", "text": "SPACE"})[0])
        self.assertTrue(imtihaan.check(f, self.maps, 1, {"kind": "crowd_in", "area": "Lumen"})[0])
        self.assertFalse(imtihaan.check(f, self.maps, 1, {"kind": "table"})[0])
        f["shots"][0].update(split={"left": "Chloroplast", "right": "Mitochondria"}, table=[{"left": "lumen", "right": "ims"}])
        self.assertTrue(imtihaan.check(f, self.maps, 1, {"kind": "table"})[0])


if __name__ == "__main__":
    unittest.main()
