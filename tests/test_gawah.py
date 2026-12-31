"""Who vouches for a number or a name that a script says (bie/brain/gawah.py). The chapter and the script on salt from sea water are our own; no lesson of BIE's stands here."""
import unittest
from copy import deepcopy

from bie.brain import gawah

CHAPTER = {"items": {"p1-i1": {"content": "Sea water holds about 35 g of salts in every litre. The chief salt is sodium chloride, NaCl."},
                     "p1-i2": {"content": "In the pans of Kutch the sun dries the brine; at 60 °C it is ready in 12 days."}}}
PART = {"section": "3.1", "misaal": "rasoi: Meenakshi ki kadhai mein ubalta paani",
        "facts": [{"id": "f1", "item": "p1-i1", "kind": "book", "fact": "Ek litre samudri paani mein lagbhag 35 g namak hote hain; mukhya namak NaCl hai."},
                  {"id": "f2", "item": "p1-i2", "kind": "book", "fact": "Kutch ki kyaariyon mein 60 °C par brine 12 din mein taiyaar hoti hai."},
                  {"id": "f3", "item": "p1-i2", "kind": "extra", "fact": "Dead Sea mein ek litre mein lagbhag 340 g namak hai."}],
        "points": [{"id": "3.1-k1", "kind": "explain", "teaches": ["p1-i1"], "uses": ["f1"], "recalls": [], "outside_book": "", "terms": [],
                    "says": ["Ek litre samudri paani mein lagbhag 35 g namak hote hain.", "Isme sabse zyada NaCl hai, jaise Meenakshi ki kadhai mein.", "Yeh 2 chammach jitna hai."]},
                   {"id": "3.1-k2", "kind": "explain", "teaches": ["p1-i2"], "uses": ["f2", "f3"], "recalls": ["3.1-k1"], "outside_book": "Dead Sea: 340 g", "terms": [],
                    "says": ["Kutch mein 60 °C par yeh 12 din mein taiyaar hoti hai.", "Dead Sea mein 340 g hai, aur hamare samudr mein 35 g."]},
                   {"id": "3.1-k3", "kind": "recap", "teaches": [], "uses": [], "recalls": [], "outside_book": "", "terms": [], "says": ["Yaad rakho: 35 g, 60 °C, 12 din."]}]}


class WhoVouchesForIt(unittest.TestCase):
    def dekho(self, badlo=None, kaun=0, kaunsi=0, part=None):
        part = deepcopy(part or PART)
        if badlo:
            says = part["points"][kaun]["says"]
            self.assertIn(badlo[0], says[kaunsi])
            says[kaunsi] = says[kaunsi].replace(*badlo)
        return gawah.look(part, CHAPTER)

    def test_a_script_whose_facts_are_listed_is_left_alone(self):
        self.assertEqual(self.dekho(), [])

    def test_a_number_that_nothing_beside_the_line_has_is_looked_at_again(self):
        (pid, n, line, why), = self.dekho(("35 g", "45 g"))
        self.assertEqual((pid, n), ("3.1-k1", 1))
        self.assertIn("the number 45 is in nothing this point rests on, nor in the chapter", why)

    def test_a_number_of_another_place_in_the_chapter_is_no_witness_here(self):
        (_, _, _, why), = self.dekho(("35 g", "60 g"))
        self.assertIn("the number 60 is in nothing this point rests on; the chapter has it elsewhere", why)

    def test_a_name_that_nobody_has_said_is_looked_at_again(self):
        (pid, n, _, why), = self.dekho(("Kutch mein", "Yahan Sambhar mein"), 1)
        self.assertEqual((pid, n), ("3.1-k2", 1))
        self.assertIn("the name Sambhar", why)
        self.assertEqual(self.dekho(("NaCl hai", "NaCl-Kutch hai"), 0, 1), [])       # two known names said together

    def test_a_number_inside_a_longer_one_is_no_witness(self):
        self.assertEqual(len(self.dekho(("35 g", "3.5 g"))), 1)
        self.assertEqual(len(self.dekho(("340 g", "34 g"), 1, 1)), 1)

    def test_what_is_written_two_ways_is_one(self):
        self.assertEqual(gawah.saaf("P 700 aur CO₂"), "p700 aur co2")
        self.assertEqual(gawah.ank("P700, 0.04 aur 1,000 par 7."), {"0.04", "1,000", "7"})
        self.assertEqual(gawah.ank("v² = u² + 19.6y, aur 10⁻³ se 4.9t²"), {"19.6", "10", "4.9"})
        self.assertEqual(gawah.naam("Yahan Kutch hai. Phir CO₂ gayi: Wahan bhi."), {"Kutch", "CO₂"})

    def test_what_a_line_works_out_or_takes_as_an_example_is_not_asked_for(self):
        self.assertEqual(self.dekho(("Yeh 2 chammach jitna hai.", "Do litre mein 2 × 35 = 70 g."), 0, 2), [])      # the number engines do this working again
        self.assertEqual(self.dekho(("Yeh 2 chammach jitna hai.", "Socho, aapke paas 8 litre paani hai."), 0, 2), [])

    def test_a_number_is_asked_for_once(self):
        part = deepcopy(PART)
        part["points"][0]["says"] += ["Is mein 45 g aur milao.", "Ab 45 g ghul gaya."]
        self.assertEqual([(r[0], r[1]) for r in self.dekho(part=part)], [("3.1-k1", 4)])

    def test_the_first_line_of_a_sentence_is_no_name(self):
        self.assertEqual(self.dekho(("Isme sabse", "Shaam ko sabse"), 0, 1), [])


if __name__ == "__main__":
    unittest.main()
