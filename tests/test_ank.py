"""BIE's number engine (bie/brain/ank.py): units, numbers as printed, rounding the book's way, sourced constants, and
the checks that catch the R2 faults the khakas predicted (SAB.md 2d ii)."""
from __future__ import annotations

import math
import unittest
from decimal import Decimal

from bie.brain import ank


def kinds(text: str, symbols=None) -> list[tuple[str, str]]:
    return [(f["kind"], f["says"]) for f in ank.check(text, symbols)]


class TheUnits(unittest.TestCase):
    def test_symbols_prefixes_and_powers(self):
        self.assertEqual(ank.unit("kg m² s⁻²").dim, ank.ENERGY)
        self.assertAlmostEqual(ank.unit("km h⁻¹").factor, 1000 / 3600)
        self.assertEqual(ank.unit("J mol⁻¹ K⁻¹").dim, ank.dim(M=1, L=2, T=-2, Theta=-1, N=-1))
        self.assertEqual(ank.unit("J/mol K").dim, ank.unit("J mol⁻¹ K⁻¹").dim)
        self.assertAlmostEqual(ank.unit("cm³").factor, 1e-6)
        self.assertAlmostEqual(ank.unit("L atm").factor, 101.325)
        self.assertEqual(ank.unit("m s-1").dim, ank.VELOCITY)          # a superscript lost, its minus kept
        self.assertEqual(ank.unit("N m²/kg²").dim, ank.dim(M=-1, L=3, T=-2))

    def test_words(self):
        self.assertEqual(ank.unit("metre per second").dim, ank.VELOCITY)
        self.assertEqual(ank.unit("joules").dim, ank.ENERGY)
        self.assertEqual(ank.unit("square metre").dim, ank.AREA)
        self.assertEqual(ank.unit("metre per second squared").dim, ank.ACCELERATION)

    def test_what_is_not_a_unit(self):
        self.assertIsNone(ank.unit("apples"))
        self.assertIsNone(ank.unit("NaCl"))
        self.assertIsNone(ank.unit("H₂O"))

    def test_dimension_formula_is_written_the_book_way(self):
        self.assertEqual(ank.formula(ank.ENERGY), "[M L² T⁻²]")
        self.assertEqual(ank.formula(ank.ONE), "[M⁰ L⁰ T⁰]")


class TheNumbers(unittest.TestCase):
    def test_powers_of_ten_as_printed(self):
        cases = {"1.6 × 10⁻¹⁹ C": Decimal("1.6E-19"), "6.4 ´ 10⁶ m": Decimal("6.4E6"),
                 "1.06 ×10–10m": Decimal("1.06E-10"), "3 x 10^8 m/s": Decimal("3E8"), "2.5e-3 kg": Decimal("2.5E-3")}
        for text, value in cases.items():
            n = ank.read_numbers(text)[0]
            self.assertEqual(n.value, value, text)
            self.assertIsNotNone(n.unit, text)

    def test_indian_grouping_and_multipliers(self):
        self.assertEqual(ank.read_numbers("3,50,000")[0].value, 350000)
        self.assertEqual(ank.read_numbers("3,50,000")[0].grouping, "indian")
        self.assertEqual(ank.read_numbers("350,000")[0].grouping, "international")
        self.assertEqual(ank.read_numbers("1,500,00")[0].grouping, "wrong")
        self.assertEqual(ank.read_numbers("20 lakh people")[0].value, 2000000)
        self.assertEqual(ank.read_numbers("1.4 billion")[0].value, Decimal("1.4E9"))

    def test_a_lost_superscript_is_seen_only_after_a_decimal(self):
        lost = ank.read_numbers("1.602176634 × 1019 C")[0]
        self.assertTrue(lost.lost_superscript)
        self.assertEqual(lost.power, 19)
        product = ank.read_numbers("5 × 100 g")[0]
        self.assertFalse(product.lost_superscript)
        self.assertEqual(product.value, 500)

    def test_significant_figures(self):
        for text, n in {"0.002308": 4, "4.700": 4, "12300": 3, "2.30": 3, "6.022": 4, "0": 1, "1,500": 2}.items():
            self.assertEqual(ank.sig_figs(text), n, text)

    def test_si_value(self):
        n = ank.read_numbers("52.9 pm")[0]
        self.assertAlmostEqual(n.si, 5.29e-11)


class TheBooksRounding(unittest.TestCase):
    def test_keph101_examples(self):
        # keph101 1.3.2, word for word: 2.746 -> 2.75, 1.743 -> 1.74, 2.745 -> 2.74, 2.735 -> 2.74
        self.assertEqual(ank.round_book("2.746", 3), Decimal("2.75"))
        self.assertEqual(ank.round_book("1.743", 3), Decimal("1.74"))
        self.assertEqual(ank.round_book("2.745", 3), Decimal("2.74"))
        self.assertEqual(ank.round_book("2.735", 3), Decimal("2.74"))

    def test_only_the_first_dropped_digit_decides(self):
        self.assertEqual(ank.round_book("2.7451", 3), Decimal("2.74"))

    def test_floats_are_read_by_their_digits(self):
        self.assertEqual(ank.round_book(2.675, 3), Decimal("2.68"))     # a float would give 2.67
        self.assertEqual(ank.round_book(12345, 2), Decimal("1.2E+4"))


class TheConstantsTable(unittest.TestCase):
    def test_every_constant_has_a_unit_that_parses_and_a_source(self):
        for c in ank.CONSTANTS:
            self.assertTrue(c.source, c.key)
            self.assertTrue(c.names, c.key)
            if c.unit:
                self.assertIsNotNone(ank.unit(c.unit), c.key)
            for u in c.also:
                self.assertEqual(ank.unit(u).dim, c.dim, (c.key, u))

    def test_physical_constants_match_codata(self):
        # CODATA 2018 as NIST publishes it, typed again here so a slip in the table is caught; CI's heavy gates never
        # allow a skipped test, so scipy is compared too only where it is installed
        codata = {"c": 299792458, "h": 6.62607015e-34, "e": 1.602176634e-19, "NA": 6.02214076e23, "kB": 1.380649e-23,
                  "R": 8.314462618, "G": 6.67430e-11, "g": 9.80665, "sigma": 5.670374419e-8, "me": 9.1093837015e-31,
                  "mp": 1.67262192369e-27, "mn": 1.67492749804e-27, "eps0": 8.8541878128e-12, "mu0": 1.25663706212e-6,
                  "F": 96485.33212, "b": 2.897771955e-3, "a0": 5.29177210903e-11, "u": 1.66053906660e-27,
                  "atm": 101325, "ly": 9.4607304725808e15, "AU": 149597870700}
        for key, value in codata.items():
            self.assertTrue(math.isclose(ank.BY_KEY[key].si, value, rel_tol=1e-9), (key, ank.BY_KEY[key].si, value))
        import importlib.util
        if importlib.util.find_spec("scipy") is not None:
            from scipy import constants as sc
            for key, value in {"c": sc.c, "h": sc.h, "e": sc.e, "NA": sc.N_A, "kB": sc.k, "R": sc.R, "G": sc.G}.items():
                self.assertTrue(math.isclose(ank.BY_KEY[key].si, value, rel_tol=1e-6), (key, value))


class TheConstantChecks(unittest.TestCase):
    def test_a_lost_minus_in_a_constant(self):
        # keph101: e = 1.602176634 × 10¹⁹ C (the PDF itself has no minus)
        found = ank.check("The elementary charge e = 1.602176634 × 10¹⁹ C.")
        self.assertEqual([f["kind"] for f in found], ["constant"])
        self.assertTrue(found[0].get("power"))

    def test_a_wrong_value_by_name(self):
        found = ank.check("Avogadro's number NA = 0.02 × 10²³.")
        self.assertEqual([(f["kind"], f["constant"]) for f in found], [("constant", "NA")])

    def test_right_values_pass(self):
        text = ("The charge of an electron is 1.6 × 10⁻¹⁹ C and Planck’s constant h is 6.63 × 10⁻³⁴ J s. "
                "g = 9.8 m s⁻²; take g = 10 m s⁻². The radius of the earth is 6.4 × 10⁶ m. The gas constant R = 8.314 "
                "J mol⁻¹ K⁻¹, that is 0.0821 L atm mol⁻¹ K⁻¹; the gas constant is 0.0821. The speed of light in "
                "vacuum is 3 × 10⁸ metre per second. The distance of the moon from the earth is 3.84 × 10⁵ km. "
                "The Bohr radius is 52.9 pm.")
        self.assertEqual(ank.check(text), [])

    def test_a_symbol_needs_its_unit(self):
        # h is also a height, c a specific heat, k a spring constant: no unit of the right kind, no judgement
        self.assertEqual(ank.check("h = 20 m, c = 4186 J kg⁻¹ K⁻¹, k = 200 N m⁻¹, R = 8.0"), [])

    def test_the_value_must_follow_the_name(self):
        self.assertEqual(ank.check("The charge of an electron and the mass of a proton, 1.67 × 10⁻²⁷ kg."), [])

    def test_two_values_of_one_constant(self):
        found = kinds("The latent heat of fusion of ice is 3.33 × 10⁵ J kg⁻¹. Later: the latent heat of fusion of "
                      "ice, 3.34 × 10⁵ J kg⁻¹.")
        self.assertEqual([k for k, _ in found], ["two_values"])

    def test_rounded_values_are_not_two_values(self):
        self.assertEqual(ank.check("g = 9.8 m s⁻². Elsewhere g = 9.81 m s⁻², and take g = 10 m s⁻²."), [])

    def test_stp_volumes(self):
        # "STP volume used inconsistently" (kech101): both are right for their own STP, so say which
        found = kinds("The molar volume is 22.4 L mol⁻¹ ... the molar volume of an ideal gas is 22.7 L mol⁻¹.")
        self.assertEqual([k for k, _ in found], ["two_values"])


class KelvinsCapital(unittest.TestCase):
    def test_a_small_k_for_kelvin(self):
        # keph101 and kech101's SI tables: "kg m² s⁻² k⁻¹"; kech101: "The Kelvin, symbol k"
        for text in ("which is equal to kg m² s⁻² k⁻¹, where", "equal to kgm²s⁻²k⁻¹ where",
                     "The Kelvin, symbol k, is the SI unit"):
            self.assertEqual([f["kind"] for f in ank.check(text, formulas=False)], ["unit_case"], text)
        for text in ("in the unit J K⁻¹", "5 kJ mol⁻¹ and 3 km s⁻¹"):
            self.assertEqual([f["kind"] for f in ank.unit_case(text)], [], text)


class WhatTheRealBooksTaught(unittest.TestCase):
    """Each case was a wrong finding on the 64 chapters' text layer (10 December 2026), or a right one to keep."""

    def test_left_alone(self):
        for text in ("Thus, the diameter of the earth is 17 orders of magnitude larger than the hydrogen atom.",
                     "Taking up as positive, a = –g = –9.8 m s⁻²; the acceleration due to gravity, –10 m s⁻².",
                     "2.303 R = 4.576 cal/mol K = 19.15 J/mol K",
                     "in atomic mass unit (u). The mass of NaCl is 58.5 u.",
                     "The density of water at 4oC (277 K) is 1.0 × 10³ kg m⁻³.",
                     "1 cal = 4.186 J", "the length is 10 cm\n= 0.5 m on the other side",
                     "The dimensions of force are [M] [L]/[T]2 =\n[M L T–2].",
                     "Percentage of C = 0.198×100 = 19.8"):
            self.assertEqual(ank.check(text, formulas=False), [], text)

    def test_kept(self):
        # keph202: "104 atm" from 104 × 10⁵ Pa; keph203: two values of water's specific heat; keph101: the e misprint.
        # 14 December 2026: the book layer breaks the chain before its "≈"; the khaka counts the step a fault, so it is
        # found there too (an "=" on the next line is still left alone, test_left_alone)
        self.assertEqual([f["kind"] for f in ank.check("104.01 × 10⁵ Pa\n≈ 104 atm", formulas=False)], ["conversion"])
        self.assertEqual([f["kind"] for f in ank.check("104.01 × 10⁵ Pa ≈ 104 atm")], ["conversion"])
        found = ank.check("The specific heat of water is 4.18 × 10³ J kg⁻¹ K⁻¹. ... specific heat of water "
                          "= 4186 J kg⁻¹ K⁻¹.")
        self.assertEqual([f["kind"] for f in found], ["two_values"])
        found = ank.check("e = 1.602176634´10¹⁹ C", formulas=False)
        self.assertEqual([f["kind"] for f in found], ["constant"])

    def test_older_values_are_minor(self):
        found = ank.check("1 amu = 1.66056×10⁻²⁴ g")
        self.assertEqual([(f["kind"], f.get("minor")) for f in found], [("conversion", True)])
        self.assertEqual([f["kind"] for f in ank.check("1 cal = 4.3 J")], ["conversion"])

    def test_a_lost_power_after_a_whole_number(self):
        n = ank.read_numbers("the sun's mass, 2×1030 kg")[0]
        self.assertEqual((n.value, n.lost_superscript), (Decimal("2E30"), True))
        self.assertEqual(ank.check("The mass of the sun is 2×1030 kg.")[0]["kind"], "superscript")


class TheOtherChecks(unittest.TestCase):
    def test_grouping(self):
        # a predicted biology fault: "1,500,00–3,500,00"
        found = kinds("RBC count 1,500,00–3,500,00 per mm³; India has 3,50,000 of them; and 350,000 more.")
        self.assertEqual(found, [("grouping", "1,500,00"), ("grouping", "3,500,00")])

    def test_lists_are_not_numbers_grouped_wrongly(self):
        self.assertEqual(ank.check("Rows 10,20 and 2,3-dimethyl."), [])

    def test_conversions(self):
        self.assertEqual(kinds("1 eV = 1.6 × 10⁻¹⁸ J."), [("conversion", "1 eV = 1.6 × 10⁻¹⁸ J")])
        self.assertEqual(ank.check("1 atm = 1.013 × 10⁵ Pa; 52.9 pm (0.529 Å); 1 kg or 1000 g."), [])

    def test_a_lost_superscript(self):
        self.assertEqual([k for k, _ in kinds("the diameter is 1.06 × 1010 m")], ["superscript"])

    def test_dimension_slips(self):
        self.assertEqual([k for k, _ in kinds("The dimensions of energy are [ML²T⁻¹].")], ["dimension"])
        self.assertEqual(ank.check("The dimensions of force are [M L T⁻²]; velocity has dimensions [L]/[T] or [L T–1]."),
                         [])
        self.assertEqual(ank.dimension_formula("[ML2T–2]"), ank.ENERGY)
        self.assertEqual(ank.dimension_formula("[L]/[T]"), ank.VELOCITY)

    def test_a_product_is_not_the_quantity_named_last(self):
        self.assertEqual(ank.check("The dimensional formula of force is mass × acceleration [M][L T⁻²]."), [])


class TheFormulas(unittest.TestCase):
    def test_lost_root_and_lost_half(self):
        self.assertIsNotNone(ank.same_dimensions("v = 2gh"))
        self.assertIsNone(ank.same_dimensions("v = √(2gh)"))
        self.assertIsNone(ank.same_dimensions("s = ut + ½at²"))
        self.assertIsNone(ank.same_dimensions("v² = u² + 2as"))
        self.assertIsNotNone(ank.same_dimensions("s = ut + ½at"))

    def test_heat_capacities(self):
        table = {"Cv": "J mol⁻¹ K⁻¹", "R": "J mol⁻¹ K⁻¹", "T": "K", "γ": ""}
        self.assertIsNotNone(ank.same_dimensions("Cv = (3/2)RT", table))
        self.assertIsNone(ank.same_dimensions("Cv = (3/2)R", table))
        self.assertIsNotNone(ank.same_dimensions("γ = (9/7)R", table))

    def test_unknown_symbols_are_left_alone(self):
        self.assertIsNone(ank.same_dimensions("E = mc²"))

    def test_broken_formulas_are_left_alone(self):
        # found on the real books: a formula cut off by the end of a line
        for text in ("v = (u + at", "v = u +", "v = √", "a = ()"):
            self.assertIsNone(ank.same_dimensions(text), text)

    def test_in_running_text(self):
        found = kinds("So v = 2gh for the stone, while v = u + at, where a is constant; a = 5 m s⁻²; t = 2; "
                      "x = 5t + 2t²; m = mass.")
        self.assertEqual(found, [("formula", "v = 2gh")])


if __name__ == "__main__":
    unittest.main()
