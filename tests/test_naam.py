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



class TheKhakasLastTerms(unittest.TestCase):
    """14 December 2026: the khakas' R6 faults the register had missed, in the books' own words."""

    def test_terms(self):
        cases = {
            "the site of light reactions and the stroma of dark reactions": "Calvin cycle",
            "unipolar (cell body with one axon only; found usually in the embryonic stage)": "dorsal root",
            "the regulation of a 24-hour (diurnal) rhythm of our body": "circadian",
            "factor label method or unit factor method or dimensional analysis": "unit-factor",
            "we call them isoelectronic species": "IUPAC",
            "the present form of blue algae have been found": "cyanobacteria",
            "Landslide scars near river Sarada at India-Nepal border, Uttar Pradesh": "Uttarakhand",
            "steel is more elastic than copper": "larger modulus",
            "minerals like iron power, black iron": "iron powder",
            # 16 December 2026: the term faults that need the meaning read
            "is often termed as the “break” or “burst” of the monsoons": "dry spell",
            "(iv) During October and November, northeast monsoon while crossing": "retreating monsoon",
            "one vibrational mode contributes two ‘squared terms’": "kT",
        }
        for text, want in cases.items():
            found = naam.check(text)
            self.assertTrue(found and want in found[0]["why"], (text, found))

    def test_left_alone(self):
        for text in ("they are called, by convention, as dark reactions. However, this should not be construed",
                     "struggling to understand the 'dark reaction'", "blue-green algae", "cyanobacteria (blue green algae)",
                     "In fact material which stretches to a lesser extent is considered to be more elastic.",
                     "Break in the Monsoon: a dry spell", "the retreating monsoon season", "the monsoon may burst in June"):
            self.assertEqual([f for f in naam.check(text) if f["kind"] == "term"], [], text)

    def test_a_form_the_book_prints_against_the_science_is_registered_with_the_science(self):
        # 20 December 2026: kebo112 prints FAD⁺; the exam takes the book's form (NIYAM S-14), so no line saying it is a fault
        self.assertIn("no charge", naam.NAME_SLIPS["FAD⁺"][0])
        self.assertEqual([f for f in naam.check("FAD ko bhi aksar FAD⁺ likha jaata hai.") if f["kind"] == "term"], [])

    def test_a_phrase_the_book_prints_against_the_science_needs_both_halves(self):
        # 20 December 2026, from both outside reviews of 12.7: the exam's "tripalmitin, a fatty acid" and the science
        book = "Calculations for a fatty acid, tripalmitin, if used as a substrate is shown"
        [entry] = naam.book_vs_science(book)
        science_only = "Tripalmitin ek triglyceride hai: ek glycerol par teen palmitic acid. Iska RQ 0.7 aata hai."
        self.assertEqual(naam.s14_missing(entry, science_only), ["the book's form"])
        both = science_only + (" Exam ke sawaal mein yeh hisaab fatty acid ke udaaharan ke naam se bhi aata hai. Yaad rakho, "
                               "tripalmitin khud ek fat hai.")
        self.assertEqual(naam.s14_missing(entry, both), [])
        fad = naam.book_vs_science("one point where FAD+ is reduced to FADH2")[0]
        self.assertEqual(naam.s14_missing(fad, "FAD ko aksar FAD⁺ likha jaata hai."), ["the science"])
        self.assertEqual(naam.s14_missing(fad, "FAD ko aksar FAD⁺ likha jaata hai; asal mein FAD par koi charge nahi."), [])
        self.assertEqual(naam.book_vs_science("Glucose is the favoured substrate."), [])

    def test_the_park_renamed(self):
        found = naam.check("Grasslands and sholas in Indira Gandhi National Park, Annamalai, Western Ghats")
        self.assertEqual([(f["kind"], f["says"]) for f in found], [("renamed", "Indira Gandhi National Park")])
        self.assertIn("2007", found[0]["why"])


if __name__ == "__main__":
    unittest.main()
