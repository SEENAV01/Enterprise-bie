"""Living things' scientific names (bie/brain/jeev.py): the books' italic names checked against the GBIF Backbone
Taxonomy (CC BY 4.0); books half A, part 5, 11 December 2026."""
from __future__ import annotations

import unittest

from bie.brain import jeev


class Register(unittest.TestCase):
    def test_the_data_carries_its_source_and_licence(self):
        reg = jeev.register()
        self.assertEqual(reg["source"]["licence"], "CC BY 4.0")
        self.assertIn("10.15468/39omei", reg["source"]["citation"])
        self.assertGreater(len(reg["names"]), 80)
        for name, row in reg["names"].items():
            self.assertIn(row["rank"], ("genus", "species"))
            self.assertEqual(" " in name, row["rank"] == "species", name)
            self.assertTrue(row["books"], name)

    def test_the_books_old_names(self):
        self.assertEqual(jeev.taxon("Rana tigrina")["accepted"], "Hoplobatrachus tigerinus")
        self.assertEqual(jeev.taxon("Amphioxus")["accepted"], "Branchiostoma")
        self.assertEqual(jeev.taxon("Panthera tigris")["class"], "Mammalia")
        self.assertIsNone(jeev.taxon("Electron"))          # an English word that is also a bird genus stays out


class Checks(unittest.TestCase):
    def test_a_synonym_and_a_wrong_case(self):
        found = jeev.check("The common frog, Rana tigrina, and Amphioxus. Our species is Homo Sapiens.")
        self.assertEqual([(f["kind"], f["says"]) for f in found],
                         [("synonym", "Rana tigrina"), ("synonym", "Amphioxus"), ("binomial_case", "Homo Sapiens")])
        self.assertIn("Hoplobatrachus tigerinus", found[0]["why"])
        self.assertIn("CC BY 4.0", found[0]["why"])

    def test_right_names_pass(self):
        self.assertEqual(jeev.check("Hoplobatrachus tigerinus; Homo sapiens; Panthera leo; Mangifera indica."), [])

    def test_names_to_set_in_italics(self):
        text = "Hippocampus is in the brain. The sea horse Hippocampus and Panthera tigris; Homo sapiens."
        names = [n for _, _, n in jeev.names_in(text)]
        self.assertEqual(names, ["Hippocampus", "Panthera tigris", "Homo sapiens"])   # not the brain's, opening a sentence
        start, end, name = jeev.names_in("the tiger, Panthera tigris.")[0]
        self.assertEqual("the tiger, Panthera tigris."[start:end], "Panthera tigris")


if __name__ == "__main__":
    unittest.main()
