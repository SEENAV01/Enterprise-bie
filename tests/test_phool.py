"""A floral formula and the diagram that is drawn from it (bie/brain/phool.py, card phool.naksha; NIYAM TG-230; 1 January 2027)."""
import unittest

from bie.brain import phool, saamaan, vastu


class TheFormula(unittest.TestCase):
    def test_the_families_of_the_syllabus(self):
        for formula, want in (("⊕ ⚥ K₍₅₎ C₍₅₎ A₅ G₍₂₎", dict(k=5, c=5, a=5, a2=0, g=2, k_jude=1, c_jude=1, a_jude=0, g_jude=1)),
                              ("% ⚥ K(5) C1+2+(2) A(9)+1 G1", dict(k=5, c=5, a=9, a2=1, g=1, k_jude=1, a_jude=1, g_jude=0)),
                              ("⊕ ⚥ P₍₃₊₃₎ A₃₊₃ G₍₃₎", dict(k=3, c=3, a=3, a2=3, g=3, k_jude=1, c_jude=1, a_jude=0, g_jude=1)),
                              ("⊕ ⚥ K2+2 C4 A2+4 G(2)", dict(k=4, c=4, a=2, a2=4, g=2, k_jude=0, c_jude=0, g_jude=1))):
            got = phool.padho(formula)
            self.assertEqual({k: got.get(k) for k in want}, want, formula)

    def test_what_is_no_formula_is_none(self):
        for text in ("", "K₂SO₄", "A = πr²", "PV = nRT", "⊕ K5 C5"):
            self.assertEqual(phool.padho(text), {}, text)

    def test_the_numbers_of_a_diagram_follow_its_formula(self):
        out, _ = saamaan.seedha([{"naam": "Phool", "card": "phool.naksha", "maan": {"naam": "⊕ ⚥ K₍₅₎ C₍₅₎ A₅ G₍₂₎", "c": 4, "g": 3}}], {}, None, {})
        self.assertEqual((out[0]["maan"]["c"], out[0]["maan"]["g"]), (5, 2))


class TheDiagram(unittest.TestCase):
    def drawn(self, **maan):
        card = vastu.cards()["phool.naksha"]
        return vastu.draw(card, dict(vastu.defaults(card), **maan))

    def test_each_part_is_there_as_often_as_it_is_told_and_comes_ring_by_ring(self):
        sepals = lambda d: sum(p["kind"] == "curve" and p["rang"] == "green" for p in d)
        anthers = lambda d: sum(p["kind"] == "circle" and p["rang"] == "gold" and bool(p.get("bhara")) for p in d) / 2
        whole = self.drawn(k=5, c=5, a=5, g=2)
        self.assertEqual((sepals(whole), anthers(whole)), (5, 5))
        self.assertEqual((sepals(self.drawn(tab=2)), anthers(self.drawn(tab=2))), (5, 0))
        self.assertEqual(anthers(self.drawn(a=3, a2=3, k=3, c=3)), 6)

    def test_a_ring_that_is_spoken_of_stands_out(self):
        ops = {p["rang"]: p["op"] for p in self.drawn(roshan_w=2) if p["kind"] == "curve"}
        self.assertEqual((ops["#e58ab0"], round(ops["green"], 2)), (1.0, .28))

    def test_petals_stand_between_sepals(self):
        import math
        mid = lambda p: math.atan2(sum(p["at"][1::2]), sum(p["at"][0::2]))
        d = [p for p in self.drawn() if p["kind"] == "curve"]
        k, c = [mid(p) for p in d if p["rang"] == "green"], [mid(p) for p in d if p["rang"] == "#e58ab0"]
        near = min(abs((a - b + math.pi) % (2 * math.pi) - math.pi) for a in k for b in c)
        self.assertAlmostEqual(near, math.pi / 5, delta=.02)


if __name__ == "__main__":
    unittest.main()
