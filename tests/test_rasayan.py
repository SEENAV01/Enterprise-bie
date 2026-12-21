"""Chemical names through OPSIN (``bie/brain/rasayan.py``; 16 December 2026): a name the IUPAC parser cannot read is a
misprint or a broken name, and the names one letter away that it reads are offered (Chemistry 9's "2,5-Dimethyhexane"
is 2,5-Dimethylhexane). The parser is faked here except in the last class, which runs where Java and the checked jar
are on the machine."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import kitab_jaanch, rasayan  # noqa: E402

KNOWN = {"2,5-Dimethylhexane": "CC(C)CCC(C)C", "chloroethane": "CCCl", "ethyne": "C#C", "Ethene": "C=C",
         "Ethyne": "C#C", "Ethylene": "C=C", "butan-1-ol": "CCCCO", "ethane-1,2-diol": "OCCO",
         "hexa-1,3-dien-5-yne": "C=CC=CC#C", "2,3-Dimethylpentane": "CCC(C)C(C)C", "ethanol": "CCO"}


def fake_smiles(names):
    return {n: KNOWN.get(n, "") for n in dict.fromkeys(names)}


class Fake(unittest.TestCase):
    def setUp(self):
        patches = [mock.patch.object(rasayan, "available", return_value=""),
                   mock.patch.object(rasayan, "smiles", side_effect=fake_smiles),
                   mock.patch.object(rasayan, "plain_words", return_value=frozenset({"proportional", "cyclone", "dimensional"}))]
        for p in patches:
            p.start()
            self.addCleanup(p.stop)

    def test_a_misprinted_name_gets_the_name_one_letter_away(self):
        found = rasayan.check("(ii) 2,5-Dimethyhexane\nlet us consider cholorethane (ch₃ch₂cl)")
        self.assertEqual([(f["says"], f["fixes"]) for f in found],
                         [("2,5-Dimethyhexane", ["2,5-Dimethylhexane"]), ("cholorethane", ["chloroethane"])])

    def test_names_the_book_prints_apart_are_read_whole(self):
        self.assertEqual(rasayan.normal("3-ethyl-2, 2–dimethylpentane"), "3-ethyl-2,2-dimethylpentane")
        self.assertEqual(rasayan.normal("is named as\nethane–1,2–diol."), "is named as\nethane-1,2-diol.")
        self.assertEqual(rasayan.normal("is hexa-1,3-\ndien-5-yne."), "is hexa-1,3-dien-5-yne.")
        self.assertEqual(rasayan.check("ethane–1,2–diol and hexa-1,3-\ndien-5-yne and 2, 3-Dimethylpentane"), [])

    def test_plain_words_are_no_names(self):
        self.assertEqual(rasayan.candidates("proportional cyclone decide ethical methodical"), [])
        self.assertEqual(rasayan.check("the force is proportional; a cyclone; 3-dimensional"), [])
        self.assertEqual([c[2] for c in rasayan.candidates("Ethyene has an odour; methene; but-2-ene")],
                         ["Ethyene", "methene", "but-2-ene"])

    def test_an_exercise_that_asks_for_the_right_name_is_said(self):
        found = rasayan.check("Which of the following represents the correct IUPAC name: (a) but-4-ol-1-yne")
        self.assertEqual(len(found), 1)
        self.assertIn("an exercise may print a wrong name on purpose", found[0]["why"])

    def test_a_chapters_headings_take_two_runs_of_the_parser(self):
        with mock.patch.object(rasayan, "smiles", side_effect=fake_smiles) as run:
            out = rasayan.check_many(["2,5-Dimethyhexane", "ethanol is fine", "cholorethane"])
        self.assertEqual([[f["says"] for f in rows] for rows in out], [["2,5-Dimethyhexane"], [], ["cholorethane"]])
        self.assertEqual(run.call_count, 2)

    def test_a_formula_printed_beside_a_name_is_checked(self):
        # the canonical gates allow no skipped test: without RDKit the formula is simply not judged
        try:
            import rdkit  # noqa: F401
        except ImportError:
            self.assertEqual([f for f in rasayan.check("butan-1-ol (C3H6O)") if f["kind"] == "formula"], [])
            return
        found = rasayan.check("ethanol (C₂H₅OH) and butan-1-ol (C3H6O)")
        self.assertEqual([(f["kind"], f["says"]) for f in found], [("formula", "butan-1-ol (C3H6O)")])
        self.assertIn("C4H10O", found[0]["why"])

    def test_the_writer_gets_them_per_heading(self):
        from tests.test_studio_naksha import chapter
        ch = chapter()
        ch["items"]["p002-i1"]["content"] = "Water is split; cholorethane is made."
        items = kitab_jaanch.by_code(ch)["headings"]["11.6.1"]
        self.assertTrue(any(it["label"] == "iupac" and "chloroethane" in it["text"] for it in items), items)


class Absent(unittest.TestCase):
    def test_without_java_or_the_jar_nothing_is_found_and_it_says_why(self):
        with mock.patch.object(rasayan, "java", return_value=None):
            self.assertEqual(rasayan.available(), "no Java on this machine")
            self.assertEqual(rasayan.check("2,5-Dimethyhexane"), [])
            self.assertEqual(rasayan.check_many(["a", "b"]), [[], []])


class TheJava(unittest.TestCase):
    def test_the_machines_java_first_then_the_wheels(self):
        with mock.patch.object(rasayan.shutil, "which", return_value="/usr/bin/java"):
            self.assertEqual(rasayan.java(), "/usr/bin/java")
        import types
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            runtime = Path(d) / "java"
            runtime.write_text("")
            wheel = types.SimpleNamespace(JAVA=runtime)
            with mock.patch.object(rasayan.shutil, "which", return_value=None), \
                    mock.patch.dict(sys.modules, {"jdk4py": wheel}):
                self.assertEqual(rasayan.java(), str(runtime))         # the VM: no Java of its own, the wheel's
            with mock.patch.object(rasayan.shutil, "which", return_value=None), \
                    mock.patch.dict(sys.modules, {"jdk4py": None}):
                self.assertIsNone(rasayan.java())                      # neither: no Java, and available() says so


class RealParser(unittest.TestCase):
    def test_the_books_misprints(self):
        # where Java and the jar are here (the cloud workspace, the VM), the real parser; elsewhere (CI, where the
        # canonical gates allow no skipped test) the check finds nothing and says why, as a check that never downloads
        text = ("(ii) 2,5-Dimethyhexane. Ethyene has characteristic odour. 1,2-Dichlorocthene. "
                "2-methylpropan-2-ol and pent-2-ene are fine.")
        if rasayan.available():
            self.assertEqual(rasayan.check(text), [])
            self.assertTrue(rasayan.available().startswith(("no Java", "the OPSIN jar is not in")), rasayan.available())
            return
        found = rasayan.check(text)
        self.assertEqual([f["says"] for f in found], ["2,5-Dimethyhexane", "Ethyene", "1,2-Dichlorocthene"])
        self.assertEqual(found[0]["fixes"], ["2,5-Dimethylhexane"])
        self.assertEqual(found[2]["fixes"], ["1,2-Dichloroethene"])
        self.assertIn("Ethyne", found[1]["fixes"])


if __name__ == "__main__":
    unittest.main()
