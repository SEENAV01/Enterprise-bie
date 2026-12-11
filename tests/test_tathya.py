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


if __name__ == "__main__":
    unittest.main()
