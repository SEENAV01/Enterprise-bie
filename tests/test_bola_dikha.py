"""Said and shown (bie/brain/bola_dikha.py, register 4.4 to 4.7): a side, a colour or a word to read that the voice and the
picture disagree on; and no rule sends a film Navin passed back for more than it did."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import bola_dikha as bd  # noqa: E402

MAPS = {"worlds": {"Naqsha": {"at": {"Fats (upar baayein)": [25, 10], "Fatty acids": [25, 30], "Acetyl CoA": [50, 60], "CO₂": [80, 60],
                                    "Glucose": [50, 10], "khaali jagah": [5, 2], "tedha": [[1, 2], [3, 4]]}}}}


def film(line, **s):
    return {"shots": [{"id": "S1", "place": "Naqsha", "sentences": [dict(roman=line, **s)]}]}


class Sides(unittest.TestCase):
    def test_a_side_said_the_wrong_way_round_is_caught(self):
        self.assertEqual(bd.disha(film("Fats ke neeche Fatty acids hai."), MAPS), [])
        self.assertTrue(bd.disha(film("Fats ke upar Fatty acids hai."), MAPS))
        self.assertTrue(bd.disha(film("Acetyl CoA ke baayen CO₂ hai."), MAPS))
        self.assertEqual(bd.disha(film("Acetyl CoA ke daayen CO₂ hai."), MAPS), [])
        self.assertTrue(bd.disha(film("Sabse upar Acetyl CoA hai."), MAPS))
        self.assertEqual(bd.disha(film("Sabse upar Glucose hai."), MAPS), [])

    def test_what_the_map_does_not_have_is_no_fault(self):
        for line in ("Uske neeche Glucose hai.", "Fats ke neeche Ribosome hai.", "Uske upar ka plus uska charge batata hai.",
                     "Fats ke daayen Fatty acids hai."):                                     # on one column: neither side
            self.assertEqual(bd.disha(film(line), MAPS), [], line)


class SidesOfALivingWorld(unittest.TestCase):
    """The world of a chain is a picture with places too: our own grain, barn and market."""
    AT = {"k": [10, 48], "h": [50, 20], "m": [60, 80]}

    def said(self, line, **seekha):
        from tests.test_ghatna import BEEJ
        return bd.disha_duniya({"shots": [{"id": "S1", "place": "Dhaara: Kheti", "sentences": [{"roman": line}], "ghatna": {"parchi": {**BEEJ, "naam": "Kheti"}, "world": {"at": self.AT}, "seekha": seekha}}]})

    def test_a_line_that_begins_with_a_side(self):
        self.assertEqual([self.said(x) for x in ("Upar dekho, yeh khalihan hai.", "Baayein khet hai.", "Neeche ki taraf ek pul hai.")], [[], [], []])
        self.assertIn("lies elsewhere", self.said("Ab neeche ka dabba khalihan hai.")[0])
        self.assertIn("lies elsewhere", self.said("Upar dekho, yeh khet hai.")[0])            # far out on the left, and at no height to speak of
        self.assertIn("(10 across, 48 down)", self.said("Upar dekho, yeh Kyaari hai.", Kyaari="@khet")[0])      # by the name that this heading has for it


class ColoursAndReading(unittest.TestCase):
    KOSH = {"vastu_kosh": [{"naam": "Phosphate", "rang": "narangi"}, {"naam": "Glucose", "rang": "halka neela"}]}

    def test_a_said_colour_of_another_family(self):
        self.assertTrue(bd.rang(film("Dekho, hara phosphate juda."), self.KOSH))
        self.assertEqual(bd.rang(film("Dekho, narangi phosphate juda."), self.KOSH), [])
        self.assertEqual(bd.rang(film("Dekho, peela phosphate juda."), self.KOSH), [])       # a neighbour: the light, not a fault
        self.assertEqual(bd.rang(film("Hari patti mein glucose banta hai."), self.KOSH), [])

    def test_more_words_than_the_line_has_time_for(self):
        card = [{"label": "Phosphoenolpyruvate carboxylase enzyme mesophyll cytoplasm mein milta aur bundle sheath mein nahi"}]
        self.assertTrue(bd.padhna(film("Dekho.", pins=card)))
        self.assertEqual(bd.padhna(film("Dekho.", pins=card, seconds=9)), [])
        self.assertEqual(bd.padhna(film("Glucose banta hai.", pins=[{"label": "Glucose"}])), [])
        self.assertEqual(bd.raftaar(film("Dekho.", seconds=9)), {"drishya_second": 9.0, "sabse_lamba": 9.0})


class PassedFilmsStay(unittest.TestCase):
    """Register 4.7: a new film rule that finds more wrong with a film Navin passed than was found when it was measured is
    looked at before it is merged (the film is never changed for the rule)."""

    def test_no_rule_finds_more_in_a_passed_film(self):
        from tools import film_again
        had = json.loads((ROOT / "bie/brain/teen_set.json").read_text(encoding="utf-8"))["passed_faults"]
        for one in film_again.passed():
            got = film_again.again(one)
            self.assertLessEqual(len(got["after"]), had[one["id"]], (one["id"], got["after"]))
            self.assertEqual(got["exam"][0], got["exam"][1], one["id"])


if __name__ == "__main__":
    unittest.main()
