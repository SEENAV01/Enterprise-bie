"""Which way is "more" on a scale (bie/brain/paimana.py). Navin's review of 11.6, 31 December 2026: "Greater redox potential ki scientific wording ... verify karke sudharo." The sentences here are the tests' own."""
import unittest

from bie.brain import paimana


def kinds(text, near=""):
    return [(f["kind"], f["key"]) for f in paimana.check(text, near)]


class Scales(unittest.TestCase):
    def test_every_scale_names_what_is_right_and_where_it_stands(self):
        self.assertEqual(len({p["id"] for p in paimana.PAIMANE}), len(paimana.PAIMANE))
        for p in paimana.PAIMANE:
            self.assertTrue(p["sach"] and p["srot"] and {s for s, _ in p["asar"]} == {-1, 1}, p["id"])

    def test_the_effect_of_the_other_end_is_a_fault_on_any_scale(self):
        for wrong, right, key in (
                ("Zyada negative redox potential wala molecule electron ko zor se kheenchta hai.", "Zyada negative redox potential wala molecule electron aasaani se de deta hai.", "redox"),
                ("Zyada positive reduction potential wala molecule strong reducing agent hai.", "Zyada positive reduction potential wala molecule strong oxidising agent hai.", "redox"),
                ("Jis acid ka pKa zyada, woh strong acid hai.", "Jis acid ka pKa kam, woh strong acid hai.", "pka"),
                ("Zyada negative total energy wala satellite kam stable hai.", "Zyada negative total energy wala satellite zyada stable hai.", "bandhan"),
                ("Jis enzyme ka Km kam, uski low affinity hai.", "Jis enzyme ka Km kam, uski high affinity hai.", "km"),
                ("Kam negative electron gain enthalpy wala atom electron jaldi le leta hai.", "Zyada negative electron gain enthalpy wala atom electron jaldi le leta hai.", "egh")):
            self.assertEqual(kinds(wrong), [("ulta", key)], wrong)
            self.assertEqual(kinds(right), [], right)

    def test_two_things_in_one_sentence_keep_their_own_ends(self):
        # job bi8-b, 31 December 2026: a right sentence of a KYUN was sent back twice and the KYUN was lost
        self.assertEqual(kinds("Pehla molecule electron dheela pakadta hai, isliye electron zyada positive redox potential wale ke paas chala jaata hai."), [])
        self.assertEqual(kinds("Satellite dheela bandha hai, isliye zyada negative total energy wali orbit uske liye door hai."), [])
        for wrong in ("Uska redox potential zyada negative hai, isliye woh electron ko zor se kheenchta hai.", "Woh electron ko zor se kheenchta hai, kyunki uska redox potential zyada negative hai.", "Is acid ka pKa kam hai isliye yeh weak acid hai."):
            self.assertEqual([k for k, _ in kinds(wrong)], ["ulta"], wrong)
        for right in ("Uska redox potential zyada positive hai, isliye woh electron ko zor se kheenchta hai.", "Woh electron aasaani se deta hai, kyunki uska redox potential zyada negative hai.", "Is acid ka pKa kam hai isliye yeh strong acid hai."):
            self.assertEqual(kinds(right), [], right)

    def test_the_books_phrase_is_said_with_both_its_ways(self):
        self.assertEqual(kinds("PS I ka acceptor greater redox potential wala hai."), [("kidhar", "redox")])
        self.assertEqual(kinds("Yeh greater redox potential wala acceptor hai. Greater yaani scale par upar, aur upar matlab zyada negative."), [("do_matlab", "redox")])
        whole = "Yeh greater redox potential wala acceptor hai. Is figure mein greater matlab upar, yaani zyada negative. Chemistry mein greater ka matlab zyada positive hota hai."
        self.assertEqual(kinds(whole), [])
        first, rest = whole.split(". ", 1)
        self.assertEqual(kinds(first + ".", rest), [])                    # the words that stand beside it count

    def test_a_bare_more_on_a_scale_below_zero_is_asked_which_way(self):
        self.assertEqual(kinds("Zyada electron gain enthalpy wala atom chuno."), [("kidhar", "egh")])
        self.assertEqual(kinds("Zyada water potential se paani chalta hai."), [("kidhar", "psi")])
        self.assertEqual(kinds("Paani kam negative water potential se zyada negative ki taraf jaata hai."), [])

    def test_what_is_denied_or_names_no_scale_is_left(self):
        for text in ("Zyada negative redox potential wala molecule electron ko zor se nahi kheenchta.", "Kinetic energy zyada ho to cheez tez chalti hai.", "Zyada pressure par gas electron nahi chhodti.", ""):
            self.assertEqual(kinds(text), [], text)

    def test_a_writer_is_told_of_the_scales_a_text_names(self):
        self.assertEqual([p["id"] for p in paimana.naam_liye("downhill in terms of an oxidation-reduction or redox potential scale; the water potential of the leaf")], ["redox", "psi"])


if __name__ == "__main__":
    unittest.main()
