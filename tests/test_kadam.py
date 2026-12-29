"""The written working of a line, done again by code (bie/brain/kadam.py, 30 December 2026). The sentences are this test's own."""
import gzip
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import kadam  # noqa: E402


def wrong(text):
    return [f["says"] for f in kadam.check(text) if not f.get("minor")]


def small(text):
    return [f["why"] for f in kadam.check(text) if f.get("minor")]


class Hisaab(unittest.TestCase):
    def test_right_working_is_read_and_let_pass(self):
        for text in ("Toh Δx = 12.0 − 3.5 = 8.5 m, aur Δx/Δt = 8.5 ÷ 2.0 = 4.25 m s⁻¹.", "Speed 90 km ÷ 2 h = 45 km/h nikli.", "x = 6 × 3 + ½ × (−2) × 3² = 18 − 9 = 9 m.",
                     "Total 2 m + 50 cm = 2.5 m hua.", "Yeh 100 ÷ 3.6 = 27.8 hai.", "√(2 × 0.9 / 9.8) s = √0.184 s, yaani lagbhag 0.43 s.", "Tareekh: 3 × 10⁸ × 2 = 6 × 10⁸ m.",
                     "Yahan 70 minus 90, yaani minus 20 km per ghanta.", "Badlaav hai 24.6 minus 0, bata 6, yaani 4.1 metre per second square.", "250 ka 12 % yaani 30.",
                     "7.5 ko 0.5 se bhaag do, toh 15 milta hai.", "10 min = 600 s.", "Do row dekho: 5 + 2 = 7, aur 3 + 4 = 7."):
            self.assertTrue(kadam.workings(text), text)
            self.assertEqual(kadam.check(text), [], text)

    def test_a_wrong_result_is_named_with_the_true_one(self):
        found = kadam.check("Toh Δx = 12.0 − 3.5 = 9.5 m.")
        self.assertEqual(len(found), 1)
        self.assertIn("8.5", found[0]["why"])
        for text in ("x = 6 × 3 + ½ × (−2) × 3² = 18 − 9 = 8 m.", "Yahan 70 minus 90, yaani 20 km per ghanta.", "Badlaav hai 24.6 minus 0, bata 6, yaani 5.1 metre per second square.",
                     "250 ka 12 % yaani 25.", "7.5 ko 0.5 se bhaag do, toh 3.75 milta hai.", "10 min = 60 s.", "Do row dekho: 5 + 2 = 7, aur 3 + 4 = 8.", "Yeh 100 ÷ 3.6 = 28.7 hai."):
            self.assertEqual(len(wrong(text)), 1, text)

    def test_the_first_wrong_step_is_the_one_named(self):
        self.assertEqual(wrong("y = 4 × 5 + 6 = 20 + 9 = 29."), ["4 × 5 + 6 = 20 + 9"])

    def test_a_value_cut_short_is_only_looked_at_and_lagbhag_lets_it_be(self):
        self.assertEqual(wrong("Area 9.8 × 3.1 = 30 m² hai."), [])
        self.assertIn("lagbhag", small("Area 9.8 × 3.1 = 30 m² hai.")[0])
        self.assertEqual(kadam.check("Area 9.8 × 3.1 = lagbhag 30 m² hai."), [])

    def test_what_is_not_working_is_left_alone(self):
        for text in ("Class mein 30 ladke aur 15 ladkiyan hain, 2 teacher.", "RuBP 5 + CO₂ 1 = 6, yeh carbon ki ginti hai.", "Charge: +4 aur −4 = 0.", "2.2 aur 2.3 mein farq hai.", "F = ma aur v = u + at yaad rakho.",
                     "Pehla sawaal: 2y = 6. Doosra sawaal: 3y = 12.", "Aaj yeh 424.68 ppm = 0.042 percent hai.", "PV = nRT", "a = 2t ho, toh pehla jod badal jaata hai."):
            self.assertEqual(kadam.check(text), [], text)


class Kadam(unittest.TestCase):
    def test_a_step_with_another_solution_is_wrong(self):
        self.assertEqual(wrong("3y + 4 = 19, isliye 3y = 15, isliye y = 5."), [])
        self.assertEqual(wrong("3y + 4 = 19, isliye 3y = 23."), ["3y + 4 = 19 → 3y = 23"])
        self.assertEqual(len(wrong("Zameen par 0 = 30 − 10t₁, yaani t₁ = 2 s.")), 1)
        self.assertEqual(wrong("Zameen par 0 = 30 − 10t₁. Toh t₁ = 3 s."), [])

    def test_a_lost_solution_is_told(self):
        self.assertIn("y = 0", small("y² = 7y, dono taraf y se bhaag do, toh y = 7.")[0])
        self.assertEqual(kadam.check("y² − 7y = 0, yaani y(y − 7) = 0, toh y = 0 ya y = 7."), [])
        self.assertEqual(kadam.check("0 = 20 − 5t², yaani t² = 4, aur t = 2 s."), [])       # a time: the negative one is rightly dropped

    def test_an_identity_that_holds_once_is_told(self):
        self.assertIn("y = 0", small("(y + 2)² = y² + 4")[0])
        self.assertEqual(kadam.check("(y + 2)² = y² + 4y + 4"), [])
        self.assertEqual(kadam.check("(a + b)² = a² + 2ab + b²"), [])
        self.assertTrue(small("(a + b)² = a² + b²"))

    def test_a_formula_simplified_and_turned_round(self):
        self.assertEqual(wrong("v = 0.05 × 3t² = 0.15t²"), [])
        self.assertEqual(wrong("v = 0.05 × 3t² = 0.15t³"), ["0.05 × 3t² = 0.15t³"])
        self.assertEqual(kadam.check("Toh x = (v² − v₀²)/2a, yaani v² = v₀² + 2ax."), [])
        self.assertEqual(len(wrong("Toh x = (v² − v₀²)/2a, yaani v² = v₀² − 2ax.")), 1)
        self.assertEqual(len(wrong("F = ma, toh a = m/F.")), 1)

    def test_a_ratio_of_three_measures(self):
        self.assertEqual(kadam.check("Dabba 30 cm lamba, 15 cm chauda aur 10 cm ooncha hai, toh anupaat 6 : 3 : 2 hai."), [])
        self.assertEqual(len(wrong("Dabba 30 cm lamba, 15 cm chauda aur 12 cm ooncha hai, toh anupaat 6 : 3 : 2 hai.")), 1)


class Nahi_padha(unittest.TestCase):
    def test_what_no_rule_could_read_is_said(self):
        self.assertEqual(kadam.unread("v = d/dt(a + bt²) = 2bt."), ["v = d/dt(a + bt²) = 2bt."])
        self.assertEqual(kadam.unread("v = u + at yaad rakho. Aur 4 + 3 = 7."), [])


class Paas(unittest.TestCase):
    def test_nothing_in_the_gold_script_or_the_passed_outputs(self):
        texts = []

        def walk(x):
            if isinstance(x, dict):
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
            elif isinstance(x, str) and " " in x and "\n" not in x:
                texts.append(x)

        walk(json.loads((ROOT / "bie/brain/namuna/script_11.6.3.json").read_text(encoding="utf-8")))
        for path in sorted((ROOT / "tests/fixtures/passed_outputs/scripts").glob("*.json.gz")):
            walk(json.loads(gzip.decompress(path.read_bytes())))
        self.assertGreater(len(texts), 200)
        self.assertGreater(sum(len(kadam.workings(t)) for t in texts), 5)
        self.assertEqual([f for t in texts for f in kadam.check(t)], [])

    def test_the_writers_check_does_the_working_again(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import script_writer_check as c
        self.assertEqual([f["kind"] for f in c.numbers("Toh 12 − 5 = 8 m.")], ["hisaab"])
        self.assertEqual(c.numbers("Toh 12 − 5 = 8 m.", book=True), [])


if __name__ == "__main__":
    unittest.main()
