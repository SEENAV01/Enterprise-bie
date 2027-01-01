"""A corner that becomes round, a piece that is cut out and put elsewhere, an axis that is drawn in (bie/brain/kata_hissa.py, soch_karo.gol_kone, soch_karo.scale_badle; NIYAM TG-196 to TG-198;
1 January 2027). The sentences and the numbers here are our own."""
import unittest

from bie.brain import kata_hissa, naap_aankh, soch_film, vastu
from tests.test_apni_jagah import film
from tests.test_saamaan import pal

AXES = {"naam": "Dabbe ke axes", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 10, "y_se": 0, "y_tak": 12, "x_naam": "din", "y_naam": "dabbe"}}
MUDI = {"naam": "Bikri ki line", "card": "naap.tukde", "par": "Dabbe ke axes", "maan": {"x1": 0, "y1": 0, "x2": 4, "y2": 8, "x3": 10, "y3": 8, "kone": 3, "tak": 10}}
KADAM = {"naam": "Daam ki line", "card": "naap.tukde", "par": "Dabbe ke axes", "maan": {"x1": 0, "y1": 6, "x2": 5, "y2": 6, "x3": 5, "y3": 2, "x4": 10, "y4": 2, "kone": 4, "tak": 10}}


def khichi(world, naam):
    """The bright strokes of a thing as they are drawn: [(x1, y1, x2, y2)] of its lines, and how many curves."""
    marks = naap_aankh._marks(world, naam)
    return [g["at"] for g in marks if g["kind"] == "line" and g["op"] > 0.9], sum(g["kind"] == "curve" and g["op"] > 0.9 for g in marks)


class ACornerBecomesRound(unittest.TestCase):
    def test_it_bends_evenly_from_one_slope_to_the_other(self):
        m = dict(MUDI["maan"], gol=1)
        pts = soch_film._kone(m)
        self.assertEqual((pts[0], pts[-1]), ((0, 0), (10, 8)))
        slopes = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(pts, pts[1:])]
        self.assertTrue(all(a >= b - 1e-9 for a, b in zip(slopes, slopes[1:])))      # never back, and no jump
        self.assertLess(max(a - b for a, b in zip(slopes, slopes[1:])), 0.6)
        self.assertEqual(soch_film._kone(MUDI["maan"]), [(0, 0), (4, 8), (10, 8)])

    def test_a_step_becomes_a_slope(self):
        self.assertEqual(soch_film._kone(dict(KADAM["maan"], gol=1)), [(0, 6), (4, 6), (6, 2), (10, 2)])

    def test_the_sharp_line_is_drawn_as_it_always_was(self):
        world = vastu.things({"tasveer": "neela", "cheezein": [AXES, MUDI, KADAM]})
        lines, curves = khichi(world, "Bikri ki line")
        self.assertEqual((len(lines), curves), (2, 0))
        self.assertEqual(lines[0][2:], lines[1][:2])                       # they meet in the corner
        vastu.change(world, "Bikri ki line", {"gol": 1})
        lines, curves = khichi(world, "Bikri ki line")
        self.assertEqual((len(lines), curves), (2, 1))
        self.assertNotEqual(lines[0][2:], lines[1][:2])
        vastu.change(world, "Daam ki line", {"gol": 1})
        self.assertEqual(khichi(world, "Daam ki line")[1], 0)
        self.assertEqual(len([l for l in khichi(world, "Daam ki line")[0] if l[0] != l[2]]), 3)

    def test_it_is_round_when_the_line_says_so_and_sharp_when_it_is_pointed_at(self):
        kona = {"naam": "Mod", "card": "naap.bindu", "par": "Dabbe ke axes", "kahan": 4, "maan": {"naam": "mod"}}
        rows = [("Bikri chaar din badhi, phir ruk gayi", pal("chaar din", "Bikri ki line", seen="line bane"), pal("ruk gayi", "Mod", seen="mod par gola")),
                ("Asal mein yeh mod gol hota hai", pal("gol hota", "Bikri ki line", "roop badalna", "mod gol ho jaaye", "gol mod")),
                ("Yahi gol hissa asal hai", pal("gol hissa", "Bikri ki line", "bas dikhana", "gol mod chamke")),
                ("Nukila mod hisaab ke liye hai", pal("Nukila mod", "Mod", seen="nukila mod dikhe"))]
        _, why, after = film(rows, [AXES, MUDI, kona], {})
        gol = [float(after[i]["Bikri ki line"]["maan"]["gol"]) for i in (1, 2, 3, 4)]
        self.assertEqual((gol[0], gol[3]), (0, 0))
        self.assertTrue(0 < gol[1] <= 1.0001 and gol[2] == gol[1])
        self.assertEqual([int(after[i]["Mod"]["maan"]["dikhe"]) for i in (1, 2, 4)], [1, 0, 1])
        self.assertLess(float(after[3]["Bikri ki line"]["maan"]["r_se"]), 4)       # the bend alone is lit
        self.assertFalse([w for n in (2, 3) for w in why.get(n, [])])


class APieceIsPutElsewhere(unittest.TestCase):
    SIDE = {"naam": "Bikri ki seedhi line", "card": "naap.tukde", "par": "Dabbe ke axes", "maan": {"x1": 0, "y1": 12, "x2": 8, "y2": 0, "kone": 2, "tak": 8}}
    LEVEL = {"naam": "Beech ki leti line", "card": "naap.leti", "par": "Dabbe ke axes", "maan": {"maan": 6, "naam": "beech", "tak": 8}}
    UPAR = {"naam": "Upar ka triangle", "card": "naap.tikona", "par": "Dabbe ke axes", "maan": {"x1": 0, "y1": 12, "x2": 4, "y2": 6}}
    KHAALI = {"naam": "Khaali triangle", "card": "naap.tikona", "par": "Dabbe ke axes", "maan": {"x1": 4, "y1": 6, "x2": 8, "y2": 0}}
    ROWS = [("Shuru ke din beech se upar rahe, baad ke utne hi neeche", pal("Shuru ke din", "Upar ka triangle", "bharna-khaali", "beech ke upar aur line ke neeche ka triangle bhare"),
             pal("baad ke", "Khaali triangle", "chamakna", "line ke upar ka khaali triangle chamke")),
            ("Dono barabar nikle", pal("barabar nikle", "Upar ka triangle", "aana-jaana", "triangle ghoom kar khaali triangle mein baithe", "Khaali triangle"))]

    def test_each_stands_on_the_side_of_the_line_that_is_said(self):
        got = {x["naam"]: x for x in kata_hissa.pehchano([self.UPAR, self.KHAALI, self.SIDE], [{"pal": [p for p in r[1:]]} for r in self.ROWS])}
        self.assertEqual(set(kata_hissa.kone(got["Upar ka triangle"]["maan"])), {(0, 12), (0, 6), (4, 6)})      # under the line, not (4, 12)
        self.assertEqual(set(kata_hissa.kone(got["Khaali triangle"]["maan"])), {(4, 6), (8, 6), (8, 0)})
        self.assertEqual((got["Upar ka triangle"]["maan"].get("khaali"), got["Khaali triangle"]["maan"]["khaali"]), (None, 1))
        self.assertIs(got["Bikri ki seedhi line"], self.SIDE)

    def test_a_slopes_own_triangle_stays_one(self):
        rows = [{"pal": [pal("slope", "Upar ka triangle", "naapna", "slope ka triangle bhare, line ke neeche")]}]
        self.assertEqual(kata_hissa.pehchano([self.UPAR], rows), [self.UPAR])

    def test_it_comes_to_lie_in_the_empty_place_and_the_level_line_stays(self):
        _, why, after = film(self.ROWS, [AXES, self.SIDE, self.LEVEL, self.UPAR, self.KHAALI], {})
        self.assertEqual(int(after[1]["Beech ki leti line"]["maan"]["dikhe"]), 1)      # no line names it: one side of the piece lies on it
        self.assertEqual(int(after[2]["Beech ki leti line"]["maan"]["dikhe"]), 1)
        m = after[2]["Upar ka triangle"]["maan"]
        self.assertEqual((float(m["ghoom"]), float(m["gx"]), float(m["gy"])), (1, 4, 6))
        self.assertFalse(why.get(2))
        corners = lambda w, n: {(round(a, 3), round(b, 3)) for g in naap_aankh._marks(w, n) if g["kind"] == "poly" for a, b in zip(g["at"][::2], g["at"][1::2])}
        place = {(round(g["at"][0], 3), round(g["at"][1], 3)) for g in naap_aankh._marks(after[2], "Khaali triangle") if g["kind"] == "line"}
        self.assertTrue(corners(after[2], "Upar ka triangle") <= place)               # it is drawn exactly in the empty place

    def test_two_that_are_not_alike_never_lie_on_each_other(self):
        odd = dict(self.KHAALI, maan={"x1": 4, "y1": 6, "x2": 10, "y2": -3})
        a, b = (kata_hissa.pehchano([x], [{"pal": [p for r in self.ROWS for p in r[1:]]}])[0]["maan"] for x in (self.UPAR, odd))
        self.assertIsNone(kata_hissa.baithe(a, b))
        self.assertEqual(kata_hissa.baithe({"x1": 0, "y1": 0, "x2": 3, "y2": 0, "x3": 0, "y3": 2, "kone": 3}, {"x1": 5, "y1": 1, "x2": 8, "y2": 1, "x3": 5, "y3": 3, "kone": 3}), {"khiska": 1, "jx": 5.0, "jy": 1.0})


class AnAxisIsDrawnIn(unittest.TestCase):
    def test_the_line_stands_steeper_no_value_changes_and_the_next_line_finds_it_as_it_was(self):
        rows = [("Bikri ki line seedhi hai", pal("seedhi", "Bikri ki line", seen="line bane")),
                ("Graph ka scale badlo toh jhukaav badla dikhta hai", pal("scale badlo", "Dabbe ke axes", "roop badalna", "leta axis sikud jaaye", "leta axis aadha")),
                ("Par har din ki bikri wahi hai", pal("wahi", "Bikri ki line", "chamakna", "line chamke"))]
        _, why, after = film(rows, [AXES, MUDI], {})
        self.assertEqual([float(after[i]["Dabbe ke axes"]["maan"]["khinch"]) for i in (1, 2, 3)], [1, 0.55, 1])
        self.assertFalse(why.get(2))
        wide = lambda i: max(l[2] for l in khichi(after[i], "Bikri ki line")[0]) - min(l[0] for l in khichi(after[i], "Bikri ki line")[0])
        self.assertAlmostEqual(wide(2), 0.55 * wide(1), places=6)
        self.assertEqual(after[2]["Bikri ki line"]["maan"]["x2"], after[1]["Bikri ki line"]["maan"]["x2"])


class AnArrowsWholeNameWaits(unittest.TestCase):
    """2.4 i lines 3 and 4: "a = −g = −9.8 m/s²" stood there while the voice had said only which way it points."""
    RASTA = {"naam": "Nadi", "card": "naap.rekha", "maan": {"se": 0, "tak": 40, "naam": "x (m)"}}
    TEER = {"naam": "Bahav ka teer", "card": "naap.teer", "par": "Nadi", "maan": {"maan": 6, "naam": "b = k", "ikai": "km"}}

    def test_the_short_name_first_then_the_whole(self):
        rows = [("Bahav hamesha daayein hai", pal("hamesha daayein", "Bahav ka teer", seen="daayein mota teer, label: k")),
                ("Isliye b = k = 6 km", pal("b = k", "Bahav ka teer", seen="teer par label: b = k = 6 km", tak="6 km"))]
        _, why, after = film(rows, [self.RASTA, self.TEER], {})
        name = lambda i: (after[i]["Bahav ka teer"]["maan"]["naam"], int(after[i]["Bahav ka teer"]["maan"]["ank"]))
        self.assertEqual((name(1), name(2)), (("k", 0), ("b = k", 1)))
        self.assertFalse(why.get(2))

    def test_a_number_that_is_said_at_once_is_there_at_once(self):
        rows = [("Bahav 6 km ka hai", pal("6 km", "Bahav ka teer", seen="daayein mota teer, label: k"))]
        _, _, after = film(rows, [self.RASTA, self.TEER], {})
        self.assertEqual((after[1]["Bahav ka teer"]["maan"]["naam"], int(after[1]["Bahav ka teer"]["maan"]["ank"])), ("b = k", 1))


if __name__ == "__main__":
    unittest.main()
