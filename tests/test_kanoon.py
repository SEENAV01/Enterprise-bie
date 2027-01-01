"""A curve by its law: code works the points out, and the book's own readings are its witness (bie/brain/saancha/kanoon.py; NIYAM TG-223; 1 January 2027)."""
import copy
import math
import unittest

from bie.brain.saancha import gati, kanoon

HB = {"kya": "hill", "had": 100, "aadha": 26.6, "n": 2.7, "se": 0, "tak": 120}
LAWS = {
    "khoon": HB,
    "aabaadi": {"kya": "S", "shuru": 1, "had": 100, "dar": 1, "se": 0, "tak": 10},
    "dabaav": {"kya": "ulta", "k": 12, "se": 1, "tak": 12},
    "jhoola": {"kya": "lehar", "had": 2, "lambai": 4, "se": 0, "tak": 12},
    "rang": {"kya": "jod", "hisse": [{"kya": "ghanti", "had": 1, "beech": 430, "baayein": 20}, {"kya": "ghanti", "had": 0.8, "beech": 662, "baayein": 13}], "se": 400, "tak": 700},
    "garmi": {"kya": "ghanti", "had": 9, "beech": 37, "baayein": 12, "daayein": 4, "se": 0, "tak": 60},
    "toot": {"kya": "badhat", "shuru": 80, "dar": -0.3, "se": 0, "tak": 15},
}


class ACurveByItsLaw(unittest.TestCase):
    def test_the_line_drawn_is_the_law(self):
        aur = {k: {"naam": k, "kanoon": copy.deepcopy(q), "srot": "shakl"} for k, q in LAWS.items()}
        model, bad = gati.jodo(None, aur)
        self.assertEqual(bad, [])
        for k, q in LAWS.items():
            f, lo, hi = kanoon.rule(q), q["se"], q["tak"]
            at = [round(lo + (hi - lo) * i / 97, 4) for i in range(98)]
            tall = max(map(f, at)) - min(map(f, at))
            self.assertLess(max(abs(float(gati.x(model, k, x)) - f(x)) for x in at), 0.012 * tall, k)
            self.assertLessEqual(len(kanoon.bindu(q)), kanoon.KITNE)

    def test_known_places_of_the_laws(self):
        self.assertAlmostEqual(kanoon.rule(HB)(26.6), 50)                                   # half full at aadha, whatever n is
        self.assertAlmostEqual(kanoon.rule(LAWS["garmi"])(25), 4.5)                         # half as high "baayein" before its top
        self.assertAlmostEqual(kanoon.rule(LAWS["garmi"])(41), 4.5)
        self.assertAlmostEqual(kanoon.rule({"kya": "ulta", "k": 8, "n": 2})(4), 0.5)
        self.assertAlmostEqual(kanoon.rule(LAWS["aabaadi"])(math.log(99)), 50)              # the middle of the S
        self.assertIn([37.0, 9.0], kanoon.bindu(LAWS["garmi"]))                             # its top is a point of the line


class TheBookIsItsWitness(unittest.TestCase):
    def says(self, **q):
        return gati.jodo(None, {"khoon": {"naam": "khoon", "srot": q.pop("srot", "kitab"), "kanoon": dict(HB, **q)}})[1]

    def test_a_curve_goes_where_the_book_reads_it(self):
        self.assertEqual(self.says(gawah=[[40, 75], [104, 97]]), [])
        self.assertIn("the book has 75 at 40, and this law gives", self.says(gawah=[[40, 75]], aadha=60)[0])
        self.assertIn("outside", self.says(gawah=[[140, 99]])[0])

    def test_the_books_numbers_want_a_witness_and_a_mere_shape_does_not(self):
        self.assertIn("needs a witness", self.says()[0])
        self.assertEqual(self.says(srot="shakl"), [])

    def test_what_is_wrong_is_said(self):
        for q, word in (({"kya": "hill", "had": 1, "tak": 5}, "it needs aadha"), ({"kya": "ulta", "k": 1, "se": 0, "tak": 5}, "more than nought"), ({"kya": "hill", "had": 1, "aadha": -2, "tak": 5}, "aadha is more than nought"),
                        ({"kya": "S", "shuru": 1, "had": 5, "dar": 1, "r": 2, "tak": 5}, "r is no number of it"), ({"kya": "badhat", "shuru": 1, "dar": 900, "tak": 5}, "past every number"), ({"kya": "gol"}, "kya is one of"),
                        ({"kya": "lehar", "had": 1, "lambai": 0.1, "tak": 50}, "too many waves"), ({"kya": "jod", "hisse": [1], "tak": 3}, "2 to 6")):
            with self.assertRaisesRegex(kanoon.Galat, word):
                kanoon.bindu(q)
        self.assertIn("not both", gati.jodo(None, {"khoon": {"naam": "k", "srot": "shakl", "kanoon": HB, "points": [[0, 1], [1, 2], [2, 3]]}})[1][0])

    def test_the_writer_is_told_every_law(self):
        for k in kanoon.KANOON:
            self.assertIn(f'"{k}"', kanoon.bolo())


class InAFilm(unittest.TestCase):
    def test_a_dot_stands_on_the_law_at_its_place(self):
        """Our own curve: how much a medicine helps against its dose."""
        from bie.brain import vastu
        from tests.test_saamaan import W, pal
        from bie.brain import soch_karo
        things = [{"naam": "Graph", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 40, "x_kadam": 10, "y_se": 0, "y_tak": 100, "y_kadam": 20, "x_naam": "dose (mg)", "y_naam": "asar (%)"}},
                  {"naam": "Curve", "card": "naap.vakra", "par": "Graph", "maan": {}}, {"naam": "Ek goli", "card": "naap.bindu", "par": "Graph", "maan": {"maan": 10, "naam": "1 goli"}}]
        rows = [("Dose badhe to asar pehle tez badhta hai, phir ruk jaata hai", pal("asar", "Curve", "badhna", "curve bane")), ("Ek goli par asar 67 percent hai", pal("Ek goli", "Ek goli", seen="bindu curve par"))]
        form = {"kiska": {"Curve": "asar", "Ek goli": "asar"}, "saamaan": {W: things}, "lines": [{"n": n, "pal": list(r[1:]), "maan": []} for n, r in enumerate(rows, 1)],
                "gati_aur": {"asar": {"naam": "dawa ka asar", "srot": "kitab", "kanoon": {"kya": "hill", "had": 100, "aadha": 5, "se": 0, "tak": 40, "gawah": [[10, 67]]}}}}
        tags = {"duniya": [{"naam": W, "scale": "abstract"}], "lines": [{"n": 1, "duniya": W}, {"n": 2, "duniya": W}]}
        self.assertEqual(soch_karo.saamaan_problems(form, tags, None), [])
        got = soch_karo.likho(form, tags, [r[0] for r in rows])
        self.assertEqual((got["baaki"], got["bane"]), ({}, [1, 2]))
        world = vastu.things(got["karo"]["duniya"][W])
        dot, up, low = (vastu.spot(world, k) for k in ("Ek goli", "Graph: y 80", "Graph: y 60")) if vastu.spot(world, "Graph: y 80") else (vastu.spot(world, "Ek goli"), [], [])
        self.assertTrue(dot)
        if up:
            self.assertTrue(up[1] < dot[1] < low[1])


if __name__ == "__main__":
    unittest.main()
