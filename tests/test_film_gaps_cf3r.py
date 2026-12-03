"""Gaps the VM Claude named in its second review of film A of 11.6.3c (job cf3r, 3 December 2026), moved into BIE where
code can do it (Navin, 20:21: "yeh soch yeh tareeka claude vm ko de di na aur bie ko taaki agli baar videos ... aur bhi
behtar bane"). The rest went into the skill as ways of working (a carrier kept at the far side with a `go`, an aside's
water shown by its flow, region names where every camera keeps them)."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import studio_film  # noqa: E402


def sentence(roman, reacts):
    return {"roman": roman, "voice": "", "reacts": reacts}


class HalfAnO2(unittest.TestCase):
    def test_a_line_that_says_half_o2_names_an_o_atom(self):
        film = {"shots": [{"id": "F1", "visual": {"type": "cutaway"}, "sentences": [sentence(
            "PS II ke neeche H₂O se ½O₂ aur H⁺ banne ka teer hai.",
            [{"inputs": [{"what": "H2O"}], "outputs": [{"what": "O"}, {"what": "H+"}], "at": [30, 50]}])]}]}
        found = [p for p in studio_film.problems(film, {"teacher_lines": [], "script_lines": True})
                 if "does not name it" in p]
        self.assertEqual(found, [])                 # job cf3r drew a whole O₂ from one water because O was refused
        film["shots"][0]["sentences"][0]["roman"] = "PS II ke neeche paani toot-ta hai."
        film["shots"][0]["sentences"][0]["reacts"][0]["outputs"] = [{"what": "O"}]
        self.assertTrue([p for p in studio_film.problems(film, {"teacher_lines": [], "script_lines": True})
                         if "O takes part" in p])     # a line that says no oxygen still names no O atom


class ProductOnItsWord(unittest.TestCase):
    def test_a_product_written_with_a_subscript_lands_on_its_own_word(self):
        line = "Ek paani se oxygen ka sirf ek atom milta hai, aur do paani milkar ek poori O₂ dete hain."
        react = [{"inputs": [{"what": "O"}, {"what": "O"}], "outputs": [{"what": "O2"}], "ms": 4000}]
        delay = studio_film.timed(react, line, 8.0)[0]["delay"]
        word = line.index("O₂") / len(line) * 8.0
        self.assertAlmostEqual(delay, word - 0.45 * 4.0, places=1)    # on "O₂", not on the inputs' word "oxygen"
        self.assertGreater(delay, 4.0)


if __name__ == "__main__":
    unittest.main()
