"""BIE's name register (bie/brain/naam.py): misprinted names, renamed places, synonyms and confused terms (register R6,
SAB.md 2d ii), each found by the khakas and checked on the 64 chapters' text (10 December 2026)."""
from __future__ import annotations

import unittest

from bie.brain import naam


def kinds(text: str, book: str = "") -> list[tuple[str, str]]:
    return [(f["kind"], f["says"]) for f in naam.check(text, book)]


class Spellings(unittest.TestCase):
    def test_the_books_misprints(self):
        found = kinds("the respiratory climactic of fruits; the spiral\ncord; Plank's law; Weizascar; Gondawana")
        self.assertEqual([k for k, _ in found], ["spelling"] * 5)
        self.assertIn("respiratory climacteric", naam.check("respiratory climactic")[0]["why"])

    def test_right_forms_pass(self):
        self.assertEqual(naam.check("the climactic scene; the spinal cord; Planck's law; Gondwana; New Guinea"), [])

    def test_the_text_layers_misprints(self):
        # part 4: misprints found by code in the books' reading and in poppler's text of the same page
        found = naam.check("Photosyntesis needs light. Thererfore the coloumn rises; Bangarus (Krait); "
                           "Now reaction takes place in either of the beakers.")
        self.assertEqual([(f["kind"], f["says"]) for f in found],
                         [("misprint", "Photosyntesis"), ("misprint", "Thererfore"), ("misprint", "coloumn"),
                          ("spelling", "Bangarus"), ("spelling", "Now reaction takes place in either")])
        self.assertIn("'photosynthesis'", found[0]["why"])
        self.assertEqual(naam.check("Photosynthesis needs light; therefore the column rises. Now, reaction rates."), [])
        for wrong, (right, where) in naam.MISPRINTS.items():
            self.assertNotEqual(wrong, right.lower())
            self.assertRegex(where, r"^ke[a-z]{2}\d(?:\d\d|an|gl|ps|a1)$")


class Renamed(unittest.TestCase):
    def test_old_names(self):
        found = naam.check("Uttaranchal and Orissa. Source: Annual Report 2024-25, Ministry of Environment and Forests.")
        self.assertEqual([f["says"] for f in found], ["Uttaranchal", "Orissa", "Ministry of Environment and Forests"])
        self.assertIn("since 2007", found[0]["why"])

    def test_institutions_and_names_beside_the_new_one(self):
        self.assertEqual(naam.check("the 'Madras school' of conformational analysis; the University of Madras; "
                                    "IIT Bombay; Uttarakhand (Uttaranchal)"), [])


class TermsAndSynonyms(unittest.TestCase):
    def test_confused_terms(self):
        text = ("Mosquitoes are parasites. Meteors that at times reach the earth. The lava that cools within the crust. "
                "Mycoplasma and PPLO are found.")
        self.assertEqual([k for k, _ in kinds(text)], ["term"] * 4)
        self.assertEqual(naam.check("The mosquito carries the malarial parasite. A meteorite reaches the ground."), [])

    def test_the_book_word_first(self):
        book = "The TCA cycle starts with acetyl CoA. The TCA cycle gives ..."
        self.assertEqual(kinds("Ab Krebs cycle shuru hota hai.", book), [("synonym", "Krebs cycle")])
        self.assertEqual(naam.check("TCA cycle, jise Krebs cycle bhi kehte hain.", book), [])
        self.assertEqual(naam.check("Ab Krebs cycle shuru hota hai."), [])          # no book text, no synonym check


if __name__ == "__main__":
    unittest.main()
