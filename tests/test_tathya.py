"""BIE's fact, claim, qualifier, history, sensitive-word and misconception registers (bie/brain/tathya.py; registers R5,
R7, R10, R11, R12, R16 and R18 of SAB.md 2d ii), each entry found by the khakas and checked on the books' own text
(part 4, 11 December 2026)."""
from __future__ import annotations

import re
import unittest

from bie.brain import tathya


def keys(text: str) -> list[str]:
    return [f["key"] for f in tathya.check(text)]


class Register(unittest.TestCase):
    def test_every_entry_is_whole(self):
        seen = set()
        for e in tathya.ENTRIES:
            self.assertNotIn(e.key, seen)
            seen.add(e.key)
            self.assertIn(e.kind, tathya.KINDS)
            self.assertTrue(e.right and e.source and re.fullmatch(r"ke[a-z]{2}\d{3}", e.found), e.key)
            re.compile(e.says)
        self.assertEqual({e.kind for e in tathya.ENTRIES}, set(tathya.KINDS))

    def test_the_books_words_are_found(self):
        # each as the reader gives it, line breaks and all
        text = ("There are 20 types of amino acids and 5\ntypes of nucleotides. this time to a molecule of energy-rich "
                "NADP⁺. Lemurs occur in India, Madagascar and Africa led some. The highest peak in the Alps, Matterhorn\n"
                "and. Circulatory system is closed with single circulation. Robert Boyle (1627–1691), the English Chemist. "
                "deaf-mutism, etc. Primitive societies subsisted. quicksands in deserts.")
        self.assertEqual(keys(text), ["nucleotides5", "nadp_rich", "lemurs", "matterhorn", "frog_single",
                                      "boyle_english", "deaf_mute", "primitive_societies", "quicksand_desert"])
        f = tathya.check("Circulatory system is closed with single circulation.")[0]
        self.assertEqual(f["kind"], "dawa")
        self.assertIn("double circulation", f["why"])
        self.assertIn("taught in Biology 11, Body Fluids", f["why"])

    def test_right_statements_pass(self):
        text = ("There are 5 bases and 8 common nucleotides. NADPH is energy-rich. Lemurs occur only in Madagascar. "
                "The highest peak in the Alps is Mont Blanc. Frogs have double circulation. Robert Boyle, the "
                "Anglo-Irish chemist. A liquid is largely incompressible. Every periodic motion need not be oscillatory. "
                "Quicksand forms on river banks. The normal force is equal and opposite to the weight when the body is "
                "at rest.")
        self.assertEqual(tathya.check(text), [])

    def test_a_script_copying_the_book_is_caught(self):
        self.assertEqual(keys("Toh yaad rakho: every oscillatory motion is periodic. Aur liquid is incompressible. "
                              "Weight and the normal force are an action-reaction pair."),
                         ["oscillatory_periodic", "liquid_incompressible", "normal_reaction_weight"])

    def test_findings_are_in_text_order_with_their_start(self):
        text = "FAD⁺ is reduced. Later, Kanada (Sixth century B.C.) taught atoms."
        found = tathya.check(text)
        self.assertEqual([f["key"] for f in found], ["fad_plus", "kanada_date"])
        self.assertEqual(text[found[1]["start"]:].split(" ")[0], "Kanada")

    def test_kinds_can_be_chosen(self):
        text = "deaf-mutism; 5 types of nucleotides"
        self.assertEqual([f["key"] for f in tathya.check(text, kinds=("sanvedan",))], ["deaf_mute"])


    def test_the_khakas_last_facts(self):
        # 14 December 2026: the faults the registers had missed, each in the book's own words
        cases = {"The human body is composed of billions of cells to perform various functions.": "billions_cells",
                 "mist contains more moisture than the fog": "fog_mist", "Fogs are drier than mist": "fog_mist",
                 "most of the cyclones originate between 10°-15° north latitudes during the monsoon season":
                     "cyclone_monsoon",
                 "as we proceed from the equator towards the poles, rainfall goes on decreasing steadily": "rain_steadily",
                 "The vertical motion refers to tides.": "waves_tides_axes",
                 "Repeated activation of the muscles can lead to the accumulation of lactic acid due to anaerobic "
                 "breakdown of glycogen in them, causing fatigue.": "lactic_fatigue"}
        for text, key in cases.items():
            self.assertEqual([f["key"] for f in tathya.check(text)], [key], text)
        self.assertEqual(tathya.check("The human body is made of about 37 trillion cells."), [])


    def test_a_true_line_that_plants_a_wrong_idea(self):
        """NIYAM S-17 (Navin, 18 December 2026): the blind reviewer's point on 11.6.3, true by Mitchell, misleading to a
        learner who knows osmosis as water's movement."""
        self.assertEqual(keys("Osmotic yaani kisi cheez ka membrane ke aar-paar jaana; yahan H⁺ ka aar-paar jaana."),
                         ["osmotic_not_water"])
        self.assertEqual(keys("Osmotic yaani membrane ke aar-paar jaana, par yeh paani wala osmosis nahi; yahan H⁺ "
                              "jaate hain."), [])
        self.assertEqual(keys("Osmosis mein paani membrane ke aar-paar jaata hai."), [])

    def test_the_khakas_meaning_faults(self):
        # 16 December 2026: the faults that need the meaning read, each found where the book prints it
        cases = {"The distribution of climatic groups and types is shown in\nTable 11.1.": "koeppen_map",
                 "(i) Which one of the following is the most important constituent of the\natmosphere for human beings?":
                     "atmosphere_mcq",
                 "However, in some lower plants and in some social insects haploid\ncells also divide by mitosis.":
                     "lower_plants_mitosis",
                 "When the earth is closest to the sun\n(perihelion), around 3rd January each year,\ntidal ranges are also "
                 "much greater, with": "perihelion_tides",
                 "The tidal bulge is 15 - 16 m. Because": "fundy_range",
                 "Carbon | 506.5 | 6.1": "carbon_specific_heat",
                 "(14 units from insolation +34 units from\nterrestrial radiation) are also radiated back": "budget_terrestrial",
                 "Calculate the mass of a photon with": "photon_mass",
                 "(mg) is cancelled by the normal reaction force": "normal_reaction_name"}
        for text, key in cases.items():
            self.assertEqual([f["key"] for f in tathya.check(text)], [key], text)
        for text in ("Table 11.1 lists the climatic groups", "the momentum of a photon is h/λ",
                     "the normal force N balances the weight", "Diamond | 509 | 6.1"):
            self.assertEqual(tathya.check(text), [], text)


if __name__ == "__main__":
    unittest.main()
