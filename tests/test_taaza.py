"""BIE's dated-facts register (bie/brain/taaza.py; register R4, SAB.md 2d ii): what the books state as current that has
changed since, found in their own wording on the 64 chapters' text (10 December 2026)."""
from __future__ import annotations

import unittest

from bie.brain import taaza


def keys(text: str) -> list[str]:
    return [f["key"] for f in taaza.check(text)]


class TheBooksOwnWords(unittest.TestCase):
    def test_each_entry_in_the_wording_a_book_used(self):
        cases = {
            "Enzymes are divided into 6 classes each\nwith 4-13 subclasses": "ec6",
            "there can be a net gain of 38 ATP\nmolecules during aerobic respiration": "atp38",
            "very low in the atmosphere (between 0.03 and\n0.04 per cent)": "co2",
            "Elements with atomic number 112 and above have been reported but not yet fully authenticated and named.":
                "elements",
            "Some of the continental\nrock formations are as old as 3,200 million\nyears.": "rocks",
            "The 35 units reflected back to space ... The reflected amount of radiation\nis called the albedo": "albedo",
            "and Willy-willies in the Western\nAustralia.": "willy",
            "58° C was recorded at Al Aziziyah, Libya on\n13 September 1922.": "aziziyah",
            "The most important one is the\nKyoto protocol proclaimed in 1997.": "kyoto",
            "The year 1998 was the warmest\nyear": "warmest",
            "(IUCN) has identified certain areas\nas biodiversity hotspots": "hotspot_iucn",
            "They are called mega diversity centres. There\nare 12 such countries": "megadiverse",
            "the assignment T = 273.16 K for the triple point of water are exact relations (by\nchoice)": "triple_point",
        }
        for text, key in cases.items():
            self.assertEqual(keys(text), [key], text)

    def test_current_statements_pass(self):
        self.assertEqual(taaza.check("About 30 to 32 ATP per glucose; enzymes in 7 classes; CO₂ about 0.042 %; "
                                     "the Paris Agreement; 17 megadiverse countries; 28 states and 8 union territories."),
                         [])

    def test_every_entry_has_a_source_and_a_date(self):
        for d in taaza.DATED:
            self.assertTrue(d.source and d.found and d.now, d.key)
            self.assertRegex(d.as_of, r"^\d{4}(-\d{2})?$")


    def test_the_khakas_last_dated_facts(self):
        # 14 December 2026: kebo113's kinetin, kegy213's Durgaduani, kegy106's Bill that became the Act
        for text, key in (("Kinetin does not occur naturally in plants.", "kinetin_natural"),
                          ("A 3 MW tidal power project at Durgaduani in Sunderbans of West Bengal is under way.", "durgaduani"),
                          ("The Disaster Management Bill, 2005, defines disaster as a catastrophe", "dm_bill")):
            self.assertEqual([f["key"] for f in taaza.check(text)], [key], text)
        self.assertEqual(taaza.check("The Disaster Management Act, 2005"), [])


if __name__ == "__main__":
    unittest.main()
