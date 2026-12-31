"""A written line read with the voice (bie/brain/saath_padho.py, NIYAM TG-162): the sign that is said now is lit, and what it stands in the place of. The lines here are the tests' own."""
import unittest

from bie.brain import saath_padho as sp, samay, vastu


def came(old, new):
    return {sp.pad(new)[j]["poora"]: old[slice(*at)] for j, at in sp.jagah(old, new).items()}


class Signs(unittest.TestCase):
    def test_what_carries_something_is_a_sign(self):
        for row, want in (("v² = v₀² + 2a(y − y₀)", ["v²", "v₀²", "2", "a", "y", "y₀"]), ("0 = (20)² + 2 × (−10)", ["0", "20", "2", "−10"]), ("10 m/s × 2 s = 20 m", ["10 m/s", "2 s", "20 m"]), ("mgh = nRT", ["m", "g", "h", "n", "R", "T"]),
                          ("sabse upar v = 0", ["v", "0"]), ("KE = ½mv²", ["KE", "½", "m", "v²"]), ("dv/dt = Δv/Δt", ["dv", "dt", "Δv", "Δt"]), ("x = v cos θ", ["x", "v", "θ"]), ("pH = 7.4", ["pH", "7.4"]),
                          ("6CO₂ + 6H₂O → C₆H₁₂O₆", ["6CO₂", "6H₂O", "C₆H₁₂O₆"]), ("lim Δt→0", ["Δt", "0"]), ("", []), ("Bas yahi baat", [])):
            self.assertEqual([q["poora"] for q in sp.pad(row)], want, row)
            self.assertTrue(all(row[q["a"]:q["b"]] == q["poora"] for q in sp.pad(row)))

    def test_what_a_number_stands_in_the_place_of(self):
        self.assertEqual(came("v² = v₀² + 2a(y − y₀)", "0 = (20)² + 2 × (−10) × (y − y₀)"), {"0": "v²", "20": "v₀²", "−10": "a"})
        self.assertEqual(came("v = v₀ + at", "0 = 20 − 10t₁"), {"0": "v", "20": "v₀", "10": "a", "t₁": "t"})
        self.assertEqual(came("PV = nRT", "P × 2 = 1 × 8.31 × 300"), {"2": "V", "1": "n", "8.31": "R", "300": "T"})
        self.assertEqual(came("Profit = SP − CP", "Profit = 120 − 100"), {"120": "SP", "100": "CP"})
        self.assertEqual(came("x = v cos θ", "x = 20 × cos 60°"), {"20": "v", "60": "θ"})

    def test_a_line_worked_out_shows_what_was_worked_out(self):
        self.assertEqual(came("0 = (20)² + 2 × (−10) × (y − y₀)", "0 = 400 − 20(y − y₀)"), {"400": "(20)²", "20": "2 × (−10)"})
        self.assertEqual(came("KE = ½ × 2 × 3²", "KE = 9"), {"9": "½ × 2 × 3²"})
        self.assertEqual(came("t = 2 × 100/25", "t = 8"), {"8": "2 × 100/25"})

    def test_what_is_not_so_is_not_said(self):
        for old, new in (("0 = 400 − 20(y − y₀)", "0 = 400 − 25(y − y₀)"), ("KE = ½ × 2 × 3²", "KE = 8"), ("0 = 20 − 10t₁", "t₁ = 2 s"), ("y = y₀ + v₀t + ½at²", "0 = 45 − 5t₂²"), ("F = ma", "Bal = 6"), ("2H₂ + O₂ → 2H₂O", "4 + 2 = 6"), ("", "x = 2"), ("x = 5", "x = 5")):
            self.assertEqual(came(old, new), {}, (old, new))


class InALine(unittest.TestCase):
    def board(self, **maan):
        return [{"naam": "Board", "card": "naap.board", "maan": {"dikhe": 1, "p1": "", "p2": "", **maan}}]

    def test_each_sign_is_lit_as_the_voice_comes_to_it(self):
        text = samay.Bola.of("Ab numbers rakho: F = 2 × 3, bas itna.")
        s = {"text": text, "dur": 9.0, "badlo": [{"thing": "Board", "maan": {"p2": "F = 2 × 3"}, "at": 0.4, "ms": 500}]}
        sp.lagao([s], self.board(p1="F = ma"))
        rows = s["ungli"]
        self.assertEqual([[vastu.CHINH_BINA.sub("", str(v)) for v in b["maan"].values()] for b in rows if "p2" in b["maan"]][0], ["F = 2 × 3"])
        self.assertEqual([b["maan"] for b in rows[:4]], [{"p2": "⟪F⟫ = 2 × 3"}, {"p2": "F = ⟪2⟫ × 3", "p1": "F = ⟪m⟫a"}, {"p2": "F = 2 × ⟪3⟫", "p1": "F = m⟪a⟫"}, {"p2": "F = 2 × 3", "p1": "F = ma"}])      # and then the board is as it was
        times = [b["at"] for b in rows]
        self.assertEqual(times, sorted(times))
        self.assertAlmostEqual(times[1], text.when(text.index("2 ×"), 9.0), delta=0.02)
        self.assertLess(times[-1], 9.0)
        self.assertEqual(s["badlo"], [{"thing": "Board", "maan": {"p2": "F = 2 × 3"}, "at": 0.4, "ms": 500}])      # what the form says is not touched

    def test_a_result_is_taken_up_again(self):
        s = {"text": "Toh 10 m/s × 2 s = 20 m.", "dur": 6.0, "badlo": [{"thing": "Board", "maan": {"p2": "10 m/s × 2 s = 20 m"}, "at": 0.1, "ms": 300}]}
        sp.lagao([s], self.board(p1="(20 + 0)/2 = 10 m/s"))
        self.assertEqual(s["ungli"][0]["maan"], {"p2": "⟪10 m/s⟫ × 2 s = 20 m", "p1": "(20 + 0)/2 = ⟪10 m/s⟫"})

    def test_what_is_not_read_out_or_not_seen_is_left_alone(self):
        line = {"text": "Force nikaalo: F = 2 × 3.", "dur": 6.0}
        for things, badlo in ((self.board(p1="F = 4 × 5"), []), (self.board(p1="F = 2 × 3", dikhe=0), []), ([{"naam": "Graph", "card": "naap.graph", "maan": {}}], []), ([], []), (self.board(p1="F | = | 2 × 3"), [])):
            s = dict(line, badlo=badlo)
            sp.lagao([s], things)
            self.assertNotIn("ungli", s, things)

    def test_the_board_goes_on_from_line_to_line(self):
        one = {"text": "Likho F = ma.", "dur": 4.0, "badlo": [{"thing": "Board", "maan": {"p1": "F = ma"}, "at": 0.1, "ms": 300}]}
        two = {"text": "Ab F = 2 × 3 hai.", "dur": 5.0, "badlo": [{"thing": "Board", "maan": {"p2": "F = 2 × 3"}, "at": 0.1, "ms": 300}]}
        sp.lagao([one, two], self.board())
        self.assertIn({"p2": "F = ⟪2⟫ × 3", "p1": "F = ⟪m⟫a"}, [b["maan"] for b in two["ungli"]])


if __name__ == "__main__":
    unittest.main()
