"""Raah (30 December 2026): does each road go the way its line asks, and is each name on its thing, with no science known. The sentences here are our own."""
import copy
import gzip
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import raah, sach  # noqa: E402


def box(x1, y1, x2, y2, share=8):
    return {"box": [x1, y1, x2, y2], "poly": [[x1, y1], [x2, y1], [x2, y2], [x1, y2]], "share": share}


NADI = {"worlds": {"Nadi": {"areas": {"Pahaad": box(2, 5, 25, 40), "Nadi": box(26, 30, 70, 45), "Samundar": box(72, 40, 98, 95), "tanki (andar)": box(30, 60, 50, 90)}},
                   "Dil": {"areas": {"Baayan hissa": box(55, 30, 80, 80), "Daayan hissa": box(20, 30, 45, 80), "Lungs": box(20, 2, 80, 18)}},
                   "Bazaar": {"areas": {"Kisaan": box(3, 40, 20, 70), "Mandi": box(40, 40, 60, 70), "Dukaan": box(80, 40, 97, 70)}}}}


def film(place, *lines):
    return {"shots": [{"id": "S1", "place": place, "sentences": [dict(roman=r, **more) for r, more in lines]}]}


def road(what, a, b, **more):
    return dict(what=what, points=[list(a), list(b)], count=1, **more)


class TheLineSaysTheWay(unittest.TestCase):
    def test_a_road_that_ends_where_the_line_says_it_begins_is_wrong_in_any_subject(self):
        for place, line, what, a, b in (("Nadi", "Paani Pahaad se utarkar aata hai.", "water", (12, 20), (45, 38)),
                                        ("Nadi", "Aakhir mein paani Samundar mein gir jaata hai.", "water", (45, 38), (85, 60)),
                                        ("Dil", "Khoon Lungs tak jaata hai.", "khoon", (32, 50), (50, 10)),
                                        ("Bazaar", "Anaaj ki bori Kisaan se nikalti hai.", "anaaj", (10, 55), (50, 55)),
                                        ("Bazaar", "Phir anaaj Dukaan tak pahunchta hai.", "anaaj", (50, 55), (88, 55))):
            with self.subTest(line=line):
                self.assertEqual(raah.dekho(film(place, (line, {"moves": [road(what, a, b)]})), NADI)["galti"], [])
                back = raah.dekho(film(place, (line, {"moves": [road(what, b, a)]})), NADI)["galti"]
                self.assertEqual(len(back), 1, back)
                self.assertIn("S1 sentence 1", back[0])

    def test_what_the_line_does_not_say_is_not_guessed_and_is_counted(self):
        for line in ("Ab is tasveer ko dhyan se dekho.", "Kya paani Samundar se aata hai?", "Paani Samundar se nahi aata hai.", "Samundar se zyada paani kahin nahi hai."):
            with self.subTest(line=line):
                got = raah.dekho(film("Nadi", (line, {"moves": [road("water", (45, 38), (85, 60))]})), NADI)
                self.assertEqual((got["galti"], got["raaste"], got["andekha"]), ([], 1, 1))

    def test_a_bare_andar_is_the_place_marked_andar_and_another_things_andar_is_not(self):
        away = {"moves": [road("water", (40, 75), (45, 38))]}
        self.assertTrue(raah.dekho(film("Nadi", ("Paani andar bhar raha hai.", away)), NADI)["galti"])
        self.assertEqual(raah.dekho(film("Nadi", ("Paani gubbare ke andar bhar raha hai.", away)), NADI)["galti"], [])

    def test_a_thing_made_in_a_place_and_leaving_it_is_not_going_to_it(self):
        out = {"moves": [road("anaaj", (50, 55), (88, 55))]}
        self.assertEqual(raah.dekho(film("Bazaar", ("Anaaj Mandi mein saaf hokar nikalta hai.", out)), NADI)["galti"], [])


class ManyAndAgain(unittest.TestCase):
    def test_one_of_many_against_all_the_others(self):
        rows = [road("dana", (10 + k, 50), (60 + k, 50)) for k in range(5)]
        line = "Dekho, daane kaise chalte hain."
        self.assertEqual(raah.jhund(film("Nadi", (line, {"moves": rows}))), [])
        rows[2]["points"].reverse()
        self.assertEqual([x[2] for x in raah.jhund(film("Nadi", (line, {"moves": rows})))], [2])

    def test_the_same_road_gone_both_ways_with_no_word_of_turning_back(self):
        go, back = {"moves": [road("khoon", (32, 60), (32, 20))]}, {"moves": [road("khoon", (32, 20), (32, 60))]}
        three = film("Dil", ("Ab ise dekho.", go), ("Yahan gaur karo.", go), ("Aur ek baar.", back))
        self.assertEqual([(x[1], x[2]) for x in raah.dohraav(three)], [(3, 0)])
        two = film("Dil", ("Ab ise dekho.", go), ("Aur ek baar.", back))
        self.assertEqual(len(raah.dohraav(two)), 1)                                            # one of the two is wrong: one fault, not two
        told = film("Dil", ("Ab ise dekho.", go), ("Phir khoon wapas laut aata hai.", back))
        self.assertEqual(raah.dohraav(told), [])


class NamesOnThings(unittest.TestCase):
    def test_a_name_on_another_known_thing(self):
        on = lambda label, x, y: film("Bazaar", ("Dekho.", {"pins": [{"label": label, "x": x, "y": y}]}))
        self.assertEqual(raah.dekho(on("Mandi", 50, 50), NADI)["galti"], [])
        self.assertIn("'Mandi' stands on 'Dukaan'", raah.dekho(on("Mandi", 90, 50), NADI)["galti"][0])
        self.assertEqual(raah.dekho(on("Mandi", 70, 20), NADI)["galti"], [])                  # on nothing the map knows: the other checks measure how far
        self.assertEqual(raah.dekho(on("Hawa", 90, 50), NADI)["galti"], [])                   # a name the map does not have

    def test_a_distance_is_to_the_outline_not_to_the_box(self):
        ring = {"box": [0, 0, 100, 100], "poly": [[0, 0], [100, 0], [100, 100], [0, 100], [0, 95], [95, 95], [95, 5], [0, 5]]}
        self.assertGreater(raah._door((50, 50), ring), 40)
        self.assertEqual(raah._door((97, 50), ring), 0.0)


class PassedFilms(unittest.TestCase):
    def test_no_passed_film_is_flagged_and_its_road_run_back_is(self):
        folder = ROOT / "tests" / "fixtures" / "passed_outputs" / "code_form"
        for path in sorted(folder.glob("*.json.gz")):
            with gzip.open(path, "rt", encoding="utf-8") as f:
                kept = json.load(f)
            got = raah.dekho(kept["film"], kept["maps"])
            self.assertEqual(got["galti"], [], path.name)
            self.assertLess(got["andekha"], 0.5 * got["raaste"], path.name)
        with gzip.open(folder / "b2-1163d.json.gz", "rt", encoding="utf-8") as f:
            kept = json.load(f)
        bad = copy.deepcopy(kept["film"])
        line = next(s for shot in bad["shots"] for s in shot["sentences"] if "H⁺ stroma se hi aate hain" in str(s.get("roman")))
        line["moves"][0]["points"].reverse()
        self.assertTrue(any("from 'stroma'" in x.lower() or "stroma" in x.lower() for x in sach.picture(bad, kept["maps"])))


if __name__ == "__main__":
    unittest.main()
