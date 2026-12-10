"""BIE's ledger engine (bie/brain/hisaab.py): equations as books and scripts write them, and what does not balance
(register R3, SAB.md 2d ii)."""
from __future__ import annotations

import unittest
from collections import Counter

from bie.brain import hisaab


class TheFormulas(unittest.TestCase):
    def test_brackets_hydrates_and_subscripts(self):
        self.assertEqual(hisaab.atoms("Ca(OH)₂"), Counter({"Ca": 1, "O": 2, "H": 2}))
        self.assertEqual(hisaab.atoms("CuSO₄·5H₂O"), Counter({"Cu": 1, "S": 1, "O": 9, "H": 10}))
        self.assertEqual(hisaab.atoms("K4[Fe(CN)6]"), Counter({"K": 4, "Fe": 1, "C": 6, "N": 6}))
        self.assertEqual(hisaab.atoms("C₆H₁₂O₆"), Counter({"C": 6, "H": 12, "O": 6}))

    def test_what_is_not_a_formula(self):
        for text in ("Xy2", "NADPH", "Ca(OH", "light"):
            with self.assertRaises(hisaab.NotAFormula):
                hisaab.atoms(text)

    def test_terms(self):
        t = hisaab.species("Cr₂O₇²⁻(aq)")
        self.assertEqual((t.charge, t.counts["Cr"]), (-2, 2))
        self.assertEqual(hisaab.species("2e⁻").charge, -1)
        self.assertEqual(hisaab.species("H+").charge, 1)
        self.assertEqual(hisaab.species("OH–").charge, -1)
        self.assertIsNone(hisaab.species("light"))
        self.assertTrue(hisaab.species("NADP⁺").named)
        self.assertEqual(hisaab.species("2 PGA").counts["C"], 3)


class TheBalance(unittest.TestCase):
    def test_balanced_equations(self):
        for text in ("6CO₂ + 12H₂O → C₆H₁₂O₆ + 6O₂ + 6H₂O", "2H₂O → 4H⁺ + O₂ + 4e⁻",
                     "Ca(OH)₂ + 2HCl → CaCl₂ + 2H₂O", "CuSO₄·5H₂O → CuSO₄ + 5H₂O",
                     "Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O", "H+ + OH– → H2O", "N₂ (g) + 3H₂ (g) ⇌ 2NH₃ (g)",
                     "C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O + energy", "½O₂ + 2H⁺ + 2e⁻ → H₂O"):
            self.assertEqual(hisaab.balance(text), [], text)

    def test_unbalanced_atoms_and_charge(self):
        self.assertEqual(hisaab.balance("6CO₂ + 12H₂O → C₆H₁₂O₆ + 6O₂"),
                         ["H: 24 on the left, 12 on the right", "O: 24 on the left, 18 on the right"])
        self.assertEqual(hisaab.balance("2H₂O → 4H⁺ + O₂ + 2e⁻"), ["charge: 0 on the left, +2 on the right"])

    def test_the_cells_carriers(self):
        self.assertEqual(hisaab.balance("NADP⁺ + 2e⁻ + H⁺ → NADPH"), [])
        self.assertEqual(hisaab.balance("NADP⁺ + e⁻ + H⁺ → NADPH"), ["charge: +1 on the left, 0 on the right"])
        self.assertEqual(hisaab.balance("ADP + Pi → ATP"), [])          # books leave out the water
        self.assertEqual(hisaab.balance("6CO₂ + 18 ATP + 12 NADPH → glucose + 18 ADP + 18 Pi + 12 NADP⁺"), [])
        self.assertEqual(hisaab.balance("glucose + 2 NAD⁺ + 2 ADP + 2 Pi → 2 pyruvate + 2 NADH + 2 H⁺ + 2 ATP"), [])

    def test_the_carbon_ledger(self):
        self.assertEqual(hisaab.balance("RuBP + CO₂ → 2 PGA"), [])
        self.assertEqual(hisaab.balance("RuBP + CO₂ → PGA"),
                         ["C: 6 on the left, 3 on the right", "P: 2 on the left, 1 on the right"])
        self.assertEqual(hisaab.balance("PEP + CO₂ → OAA"), [])
        self.assertEqual(hisaab.balance("pyruvate → acetyl CoA + CO₂"), ["CoA: 0 on the left, 1 on the right"])

    def test_what_it_cannot_read_is_left_alone(self):
        self.assertEqual(hisaab.balance("Light energy → chemical energy"), [])
        self.assertIsNone(hisaab.equation("water splits into oxygen → and more"))


class WhatTheRealBooksTaught(unittest.TestCase):
    """The 64 chapters' text layer (10 December 2026): three equations the books print wrong, and what to leave alone."""

    def test_three_book_errors_are_found(self):
        text = ("7.14 Consider the reactions :\n2 S₂O₃²⁻ (aq) + I₂(s) → S₄O₆²⁻(aq) + 2I⁻(aq)\n"
                "S₂O₃²⁻(aq) + 2Br₂(l) + 5 H₂O(l) → 2SO₄²⁻(aq) + 4Br⁻(aq) + 10H⁺(aq)\nWhy does the same reductant ...\n"
                "7.17 Consider the reactions:\n"
                "(b) H₃PO₂(aq) + 2CuSO₄(aq) + 2 H₂O(l) → H₃PO₄(aq) + 2Cu(s) + H₂SO₄(aq)\n"
                "Lime is made:\nCaO(s) + CO₂(g) → CaCo₃(s);\n")
        found = hisaab.check(text, whole_lines=True)
        self.assertEqual(len(found), 3)
        self.assertIn("charge: -2 on the left, +2 on the right", found[0]["why"])     # kech201 exercise 7.14
        self.assertIn("S: 2 on the left, 1 on the right", found[1]["why"])           # kech201 exercise 7.17 (b)
        self.assertIn("Co: 0 on the left, 3 on the right", found[2]["why"])          # kech105: CaCo₃ for CaCO₃

    def test_left_alone(self):
        text = ("The skeletal ionic equation is:\nMnO₄⁻(aq) + I⁻(aq) → MnO₂(s) + I₂(s)\n"
                "Enzyme action:\nE + S → ES\nS →P\n"
                "H₂ (g)+ 1 O₂ (g)→ H₂O(l);\n"
                "2Cu O(s) + Cu S(s) → 6Cu(s) + SO (g)\n"
                "Fe3+ + 3e– → Fe\n"
                "Then 6CO₂ + 12H₂O → C₆H₁₂O₆ +\n6O₂ + 6H₂O\n"
                "N (g)+ O (g) ⇌ 2NO(g)\n2NOCl(g) ⇌ 2NO(g) + Cl (g)\nH (g) + I (g) ⇌ 2HI(g)\n")    # Chemistry 6's lost 2s
        self.assertEqual(hisaab.check(text, whole_lines=True), [])
        self.assertEqual(len(hisaab.check("Yahan N(g) + O(g) ⇌ 2NO(g) hota hai.")), 1)       # in a script, it is wrong


class Labels(unittest.TestCase):
    def test_a_change_on_a_screen_is_not_an_equation(self):
        # the passed script 11.7.2 (c3) shows "ATP → ADP" on screen: a label of the change, not an equation
        self.assertEqual(hisaab.check("Screen: ATP → ADP aur NADPH → NADP⁺; H₂O → O₂; CO₂ → glucose"), [])
        self.assertEqual(len(hisaab.check("RuBP + CO₂ → PGA")), 1)
        self.assertEqual(len(hisaab.check("N₂O₄ ⇌ 3NO₂", whole_lines=True)), 1)


class TheTextCheck(unittest.TestCase):
    def test_equations_in_running_text(self):
        text = ("In the light, 2H₂O → 4H⁺ + O₂ + 2e⁻ happens on the inner side. Then RuBP + CO₂ → 2 PGA in the "
                "stroma; and ATP is made.")
        found = hisaab.check(text)
        self.assertEqual([f["says"] for f in found], ["2H₂O → 4H⁺ + O₂ + 2e⁻"])
        self.assertIn("charge", found[0]["why"])


if __name__ == "__main__":
    unittest.main()
