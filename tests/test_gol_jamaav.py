"""A cycle's bodies stand in a ring (bie/brain/gol_jamaav.py). A dairy's jars of our own; no line of any book."""
import sys
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import dhaara_parchi as dp  # noqa: E402
from bie.brain import gol_jamaav as gj  # noqa: E402
from tests.test_kyun_paar import parchi  # noqa: E402

# jars that are filled, sold and washed; the tap serves two of the three, the floor carries all, the truck brings milk to one, the shutter leads out from the full ones
JAR = parchi("Jar ka chakkar", {"khaali": {}, "bhara": {}, "ganda": {}, "doodh": {}, "paani": {}, "dhool": {"ling": "f"}},
             {"almaari": {"naam": "Almaari", "ling": "f", "hai": {"khaali": 6}}, "mez": {"naam": "Mez", "ling": "f", "hai": {"bhara": 5}}, "tokri": {"naam": "Tokri", "ling": "f", "hai": {"ganda": 5}}, "truck": {"naam": "Truck", "hai": {"doodh": 9}},
              "nal": {"naam": "Nal", "hai": {"paani": 20}}, "farsh": {"naam": "Farsh", "hai": {"dhool": 9}}, "sadak": {"naam": "Sadak", "ling": "f", "hai": {"bhara": 0, "khaali": 0}}},
             [{"naam": "Bharne wala", "leta": {"khaali@almaari": 1, "doodh@truck": 1, "dhool@farsh": 1}, "deta": {"bhara@mez": 1}}, {"naam": "Pilane wala", "leta": {"bhara@mez": 1, "paani@nal": 1, "dhool@farsh": 1}, "deta": {"ganda@tokri": 1}},
              {"naam": "Dhone wala", "leta": {"ganda@tokri": 1, "paani@nal": 1, "dhool@farsh": 1}, "deta": {"khaali@almaari": 1}}, {"naam": "Shutter", "leta": {"bhara@mez": 1}, "deta": {"bhara@sadak": 1}}])
JAR["sach"] = [{"kya": "bhara@sadak", "hota": "badhta", "srot": "ours"}]
JAR["drishya"] = "a small dairy, seen from the front, left to right: the shelf, the filler, the table"


class ARing(unittest.TestCase):
    def setUp(self):
        self.d = gj.jamaav(JAR)

    def test_the_round_stands_in_a_ring_and_what_feeds_it_in_the_middle(self):
        self.assertEqual([n for n, _, _ in self.d["ghera"]], ["almaari", "Bharne wala", "mez", "Pilane wala", "tokri", "Dhone wala"])
        self.assertEqual((self.d["beech"], self.d["beech_ko"], self.d["zameen"]), ("nal", ["Pilane wala", "Dhone wala"], "farsh"))
        self.assertEqual(sorted([n for n, _, _ in way] for way in self.d["bahar"]), [["Bharne wala", "truck"], ["mez", "Shutter", "sadak"]])

    def test_each_lies_by_the_next_and_all_within_the_picture(self):
        for (_, a, b), (_, c, d) in zip(self.d["ghera"], self.d["ghera"][1:] + self.d["ghera"][:1]):
            self.assertLess((a - c) ** 2 + ((b - d) * .5625) ** 2, 27 ** 2)
        for _, x, y in [*self.d["ghera"], *(q for way in self.d["bahar"] for q in way)]:
            self.assertTrue(6 <= x <= 94 and 6 <= y <= 94)
        turn = [(a - 50) * (d - 52) - (c - 50) * (b - 52) for (_, a, b), (_, c, d) in zip(self.d["ghera"], self.d["ghera"][1:])]
        self.assertTrue(all(v > 0 for v in turn))                    # clockwise, as the round goes

    def test_what_comes_in_is_on_the_left_and_what_goes_out_on_the_right(self):
        way = {w[0][0]: w[-1] for w in self.d["bahar"]}
        self.assertLess(way["Bharne wala"][1], way["mez"][1])

    def test_the_order_says_where_each_stands_and_no_longer_calls_it_a_row(self):
        said = dp.hukm(JAR)
        self.assertIn("ARRANGED AS ONE CLOSED RING", said)
        self.assertIn("IN THE MIDDLE of the ring: nal, large enough that its edge lies against Pilane wala and Dhone wala.", said)
        self.assertIn("for a lesson: a small dairy, seen from the front.", said)

    def test_what_is_no_such_cycle_keeps_its_scene(self):
        line = deepcopy(JAR)
        line["hisse"][2]["deta"] = {"khaali@sadak": 1}               # it does not come round
        seats = deepcopy(JAR)
        seats["jagah"]["mez"] |= {"chhota": True, "seat": {"bhara": 5}}      # electrons on the seats of a membrane
        two = deepcopy(JAR)
        two["jagah"]["kooda"] = {"naam": "Kooda", "kahan": "kooda", "hai": {"dhool": 1}}      # two things in the middle would not both touch what they feed
        for i in (0, 2):
            two["hisse"][i]["deta"]["dhool@kooda"] = 1
        for p in (line, seats, two):
            self.assertIsNone(gj.jamaav(p))
        self.assertIn("left to right", dp.hukm(line))


if __name__ == "__main__":
    unittest.main()
