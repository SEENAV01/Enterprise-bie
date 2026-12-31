"""What is written with "=" is true, worked out by code (bie/brain/barabar.py; 1 January 2027). The equations here are our own."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import barabar, sach  # noqa: E402


class WhatIsUntrue(unittest.TestCase):
    def test_two_kinds_are_never_equal(self):
        self.assertEqual(barabar.jhooth("20 m/s = 40 m"), ["20 m/s = 40 m: the two are not of one kind"])      # over the bar of a car that came at 20 m/s (2.4 k)
        self.assertEqual(barabar.jhooth("20 m/s: 40 m"), [])

    def test_a_sum_that_does_not_come_out(self):
        for text, many in (("9 − 4 = 6", 1), ("5 × 5 = 20 hota hai", 1), ("5 × 5 = 25 hota hai", 0), ("1000 × 1000 = 10 lakh", 0), ("4 − 1 = 3, 9 − 4 = 6", 1), ("21.0 cm = 2.10 m", 1), ("v = 20 − 10 × 5 = −30 m/s", 0), ("v = 20 − 10 × 5 = −20 m/s", 1), ("1 m = 10 cm", 1), ("100 km/h ÷ 3.6 ≈ 27.8 m/s", 1)):
            self.assertEqual(len(barabar.jhooth(text)), many, text)

    def test_it_is_read_as_people_write_it(self):
        for text in ("½ × 4 × 20 = 40", "1/2 × 4 s × 20 m/s = 40 m", "2(3 + 4) = 14", "25 / 11 ≈ 2.27", "2.27² ≈ 5.2", "√(2 × 0.21 / 9.8) = √0.043", "1 km/h = 1000 m ÷ 3600 s = 1/3.6 m s⁻¹", "60% = 0.6", "10 mL / 10 mL = 1",
                     "7.5 × (10/60) = 1.25 km", "g = 9.8 m/s² = 10 m/s²", "4 + 40 = 44 m", "−19.6 × (−3) = +58.8", "21.0 cm = 0.210 m"):
            self.assertEqual(barabar.jhooth(text), [], text)

    def test_what_nobody_works_out_here_is_left_alone(self):
        for text in ("v = v₀ + at", "6 CO₂ + 12 H₂O = 1 C₆H₁₂O₆", "1 mol = 18 g", "27 °C = 300 K", "1 cm = 50 km", "✕ 2 + 2 = 5", "0 = 20² + 2 × (−5) × x", "1 NADH = 2.5 ATP", "'−4, +4 +4' = 4", "", None):
            self.assertEqual(barabar.jhooth(text), [], text)


class WhereItIsAsked(unittest.TestCase):
    def test_of_what_a_film_says_and_shows(self):
        film = {"shots": [{"id": "S1", "vastu": [{"naam": "Board", "maan": {"p1": "4 − 1 = 3", "p2": ""}}], "sentences": [
            {"roman": "Char mein se ek gaya", "badlo": [{"thing": "Board", "maan": {"p2": "9 − 4 = ⟦6⟧"}}]}, {"roman": "5 × 5 = 20 hota hai"}]}]}
        self.assertEqual([x for x in sach.words(film) if "untrue" in x], ["S1 sentence 1: untrue as it is written: 9 − 4 = 6: 5 is not 6", "S1 sentence 2: untrue as it is written: 5 × 5 = 20: 25 is not 20"])

    def test_of_the_words_on_the_screen_and_of_a_script(self):
        self.assertIn('barabar.jhooth(t)', (ROOT / "tools" / "film_look.py").read_text(encoding="utf-8"))
        self.assertIn('barabar.jhooth(line)', (ROOT / "tools" / "script_writer_check.py").read_text(encoding="utf-8"))
        self.assertIn('barabar.jhooth(t)', (ROOT / "bie" / "brain" / "soch.py").read_text(encoding="utf-8"))

    def test_nothing_that_passed_is_called_untrue(self):
        """Every text of the outputs that Navin passed, and of the gold script."""
        def texts(x):
            return [x] if isinstance(x, str) else [t for v in (x.values() if isinstance(x, dict) else x if isinstance(x, list) else []) for t in texts(v)]
        files = [*(ROOT / "tests" / "fixtures" / "passed_outputs").rglob("*.json"), *(ROOT / "bie" / "brain" / "namuna").rglob("*.json")]
        self.assertTrue(files)
        for f in files:
            got = [q for t in texts(json.loads(f.read_text(encoding="utf-8"))) if ("=" in t or "≈" in t) and len(t) < 2000 for q in barabar.jhooth(t)]
            self.assertEqual(got, [], f.name)


if __name__ == "__main__":
    unittest.main()
