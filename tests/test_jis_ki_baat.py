"""What a line speaks of is what is seen, lit or crossed (NIYAM TG-173; 1 January 2027): the faults that Claude found by looking through every line of Physics 2.4's films a, b, e and h.
The sentences here are our own; the motion is BIE's own form of 2.4, which the forms on these films are measured by."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import ek_pal, maang, soch_film, soch_karo, vastu  # noqa: E402
from tests.test_apni_jagah import BOARD, film  # noqa: E402
from tests.test_saamaan import BALL, FIELD, LINE, MODEL, pal, there  # noqa: E402

SADAK = {"naam": "Sadak", "card": "naap.rekha", "maan": {"se": 90, "tak": 150, "kadam": 10, "naam": "x (m)"}}
GAADI = {"naam": "Laal gaadi", "card": "naap.gaadi", "par": "Sadak", "maan": {"maan": 100}}
TEER = {"naam": "Gaadi ka teer", "card": "naap.teer", "par": "Sadak", "maan": {"maan": 20, "ikai": "m/s", "naam": "v"}}
METER = {"naam": "Sui", "card": "naap.meter", "maan": {"maan": 20, "se": 0, "tak": 25, "kadam": 5, "ikai": "m/s", "naam": "v"}}
GHADI = {"naam": "Ghadi", "card": "naap.ghadi", "maan": {"pal": 0}}
AKSH = {"naam": "Axes", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 5, "y_se": 0, "y_tak": 25, "x_naam": "t (s)", "y_naam": "v (m/s)"}}
SEEDHI = {"naam": "Line AB", "card": "naap.tukde", "par": "Axes", "maan": {"x1": 0, "y1": 5, "x2": 4, "y2": 15, "kone": 2}}
KHADA = {"naam": "Khadi lakeer", "card": "naap.khadi", "par": "Axes", "maan": {"maan": 4}}
D = {"naam": "Point D", "card": "naap.bindu", "par": "Axes", "maan": {"maan": 4, "uncha": 0, "naam": "D"}}


def rakho(world):
    """The board's lines and which of them is lit."""
    m = world["Hisaab"]["maan"]
    return [str(m[f"p{i}"]) for i in range(1, 6) if str(m[f"p{i}"])], int(m["roshan_p"])


class OnTheBoard(unittest.TestCase):
    LIKHA = [("Pehla niyam v = v₀ + at", pal("v = v₀ + at", "Hisaab", seen="pehla niyam", tak="v = v₀ + at")), ("Doosra v² = v₀² + 2ax", pal("v² = v₀² + 2ax", "Hisaab", seen="doosra niyam", tak="v² = v₀² + 2ax"))]

    def test_the_equation_that_is_named_is_lit_and_not_the_last(self):
        rows = self.LIKHA + [("Pehli nahi badli, usme jagah aati nahi", pal("Pehli", "Hisaab", "chamakna", "v = v₀ + at chamke, label: koi badlaav nahi", "v = v₀ + at"), pal("jagah", "Hisaab", "chamakna", "us line mein jagah dhoondhe, kahin na mile"))]
        lines, _, after = film(rows, [BOARD], {})
        self.assertEqual([rakho(after[i])[1] for i in (1, 2, 3)], [1, 2, 1])
        self.assertIn("koi badlaav nahi", [e.get("likho") for e in lines["3"]])

    def test_a_whole_equation_is_lit_whole(self):
        rows = self.LIKHA + [("Yaad karo v = v₀ + at", pal("v = v₀ + at", "Hisaab", "chamakna", "board par v = v₀ + at chamke"))]
        _, _, after = film(rows, [BOARD], {})
        self.assertEqual(rakho(after[3]), (["v = v₀ + at", "v² = v₀² + 2ax"], 1))          # not "v = v₀ +" of it

    def test_a_word_on_the_exam_is_no_step_of_the_working(self):
        rows = self.LIKHA + [("Exam mein yeh poochha jaata hai", pal("Exam", "Hisaab", seen="label: Exam: dono niyam nikaalo")), ("Ab v₀ = 0 rakho", pal("v₀ = 0", "Hisaab", seen="teesri line", tak="v² = 2ax"))]
        lines, _, after = film(rows, [BOARD], {})
        self.assertIn("Exam: dono niyam nikaalo", [e.get("likho") for e in lines["3"]])
        self.assertEqual(rakho(after[4])[0], ["v = v₀ + at", "v² = v₀² + 2ax", "v² = 2ax"])

    def test_words_that_ask_are_words_also_when_they_are_crossed(self):
        self.assertEqual(maang.likhe("niyam ke neeche label: rukne tak doori?"), "rukne tak doori?")
        self.assertEqual(maang.likhe("neeche: gaadi ruk jaaye"), "")
        rows = self.LIKHA + [("Yeh rukne ki doori nahi batata", pal("nahi", "Hisaab", "chamakna", "v = v₀ + at ke neeche label: rukne tak doori? ✕"))]
        lines, why, _ = film(rows, [BOARD], {})
        self.assertEqual(why, {})
        self.assertEqual([e["likho"] for e in lines["3"] if "likho" in e], ["✕ rukne tak doori?"])

    def test_a_crossed_word_has_one_cross(self):
        rows = [("Yeh x nahi hai", pal("x nahi", "Gaadi ka teer", seen="teer ke neeche label: x ✕"))]
        lines, _, _ = film(rows, [SADAK, GAADI, TEER], {"Laal gaadi": "gaadi", "Gaadi ka teer": "gaadi"})
        self.assertEqual([e["likho"] for e in lines["1"] if "likho" in e], ["✕ x"])


class WhatMoves(unittest.TestCase):
    def test_a_thing_that_has_stopped_came_to_rest_at_a_moment(self):
        """The needle went to 0 and back to 20, and the clock stood still: 0 m/s was at no moment, since the car stands from then on (2.4 a line 29)."""
        self.assertAlmostEqual(ek_pal.kab(MODEL, "gaadi", "v", 0.0, 0.0), 4)
        self.assertEqual(ek_pal.kab(MODEL, "gaadi", "v", 0.0, 5.0), 5.0)                    # while it stands it has it now
        rows = [("Shuru mein 20", pal("20", "Sui", seen="sui 20 par", tak="20 m/s"), pal("Shuru", "Ghadi", seen="ghadi 0 par", tak="0 s")),
                ("Har second barabar ghati, na zyada na kam", pal("ghati", "Sui", "aana-jaana", "sui neeche aaye", "0 m/s", "20 m/s"), pal("zyada", "Sui", "bas dikhana", "har kadam barabar")), ("Ghadi dekho", pal("Ghadi", "Ghadi", "chamakna", "ghadi chamke"))]
        _, _, after = film(rows, [METER, GHADI], {"Sui": "gaadi", "Ghadi": "gaadi"})
        self.assertAlmostEqual(float(after[2]["Sui"]["maan"]["maan"]), 0)
        self.assertAlmostEqual(float(after[2]["Ghadi"]["maan"]["pal"]), 4)

    def test_the_arrow_of_the_only_car_is_at_the_car(self):
        """The form named another run of the same car for its arrow, and the arrow stood in the middle of the road (2.4 a line 26)."""
        own = {"Laal gaadi": "bina_brake", "Gaadi ka teer": "gaadi"}
        spec = soch_film.duniya([dict(x, gati=own[x["naam"]]) if x["naam"] in own else x for x in (SADAK, GAADI, TEER)], MODEL)
        got = vastu.things(spec)
        road = got["Sadak"]["maan"]
        self.assertAlmostEqual(got["Gaadi ka teer"]["maan"]["hat_x"], (100 - 90) / 60 * road["chaudai"] - road["chaudai"] / 2, places=2)

    def test_a_guide_line_stays_until_the_point_where_it_meets(self):
        """"Woh time axis ko jahan chhoti hai, woh D hai": the dashed line had gone before D came (2.4 b line 15)."""
        rows = [("Ek dashed line neeche aati hai", pal("dashed line", "Khadi lakeer", "dikhna", "dashed line neeche khinche")), ("Ab axis dekho", pal("axis", "Line AB", "chamakna", "line AB chamke")),
                ("Jahan woh chhooti hai, woh D hai", pal("D", "Point D", "dikhna", "jahan dashed line time axis ko chhoye, wahan bindu D"))]
        _, _, after = film(rows, [AKSH, SEEDHI, KHADA, D], {})
        self.assertTrue(all(there(after[i], "Khadi lakeer") for i in (1, 2, 3)))
        rows[2] = ("Woh D hai", pal("D", "Point D", "dikhna", "axis par bindu D"))
        self.assertFalse(there(film(rows, [AKSH, SEEDHI, KHADA, D], {})[2][3], "Khadi lakeer"))      # nobody speaks of it: it goes, as before

    def test_a_clock_waits_for_the_thing_that_is_to_go_there_a_word_later(self):
        """"Kul t₁ + t₂ = 5 s": the clock ran to 5 s on the sum while the ball still stood at its top, and the ball fell only after (2.4 g line 46)."""
        rows = [("Do second mein gend sabse upar", pal("gend", "Gend", "aana-jaana", "gend upar jaaye", tak="t = 2 s wali jagah"), pal("second", "Ghadi", "dikhna", "ghadi 2 s par", "2 s")),
                ("Kul do aur teen, yaani 5 s", pal("Kul", "Ghadi", "chamakna", "ghadi 5 s tak", "5 s"), pal("5 s", "Gend", "aana-jaana", "gend neeche tak gire", "t = 5 s wali jagah"))]
        entries, _, after = film(rows, [FIELD, LINE, BALL, GHADI], {"Gend": "ball", "Ghadi": "ball"})
        moved = {(e["badlo"], e["shabd"].lower()): e["maan"] for e in entries["2"] if e.get("badlo") and e["maan"].get("kshan", e.get("kshan")) == 5}
        self.assertEqual(sorted(moved), [("Gend", "5 s"), ("Ghadi", "5 s")])
        self.assertAlmostEqual(float(after[2]["Ghadi"]["maan"]["pal"]), 5)
        alone = [rows[0], ("Kul do aur teen, yaani 5 s", rows[1][1])]                    # the clock alone is told: it runs on its own word, as before
        entries, _, _ = film(alone, [FIELD, LINE, BALL, GHADI], {"Gend": "ball", "Ghadi": "ball"})
        self.assertEqual(sorted((e["badlo"], e["shabd"].lower()) for e in entries["2"] if e.get("badlo") and e["maan"].get("kshan", e.get("kshan")) == 5), [("Ghadi", "kul")])

        back = [rows[0], ("Phir se dekho: ek second par yahan", pal("dekho", "Ghadi", "chamakna", "ghadi 1 s par", "1 s"), pal("yahan", "Gend", "bas dikhana", "gend 1 s wali jagah", "t = 1 s wali jagah"))]
        self.assertAlmostEqual(float(film(back, [FIELD, LINE, BALL, GHADI], {"Gend": "ball", "Ghadi": "ball"})[2][2]["Ghadi"]["maan"]["pal"]), 1)      # an earlier moment is a new beginning: the clock goes there at once


class WhenAPictureOpensAgain(unittest.TestCase):
    def test_what_goes_on_its_first_word_is_not_there_and_what_is_not_seen_is_ready(self):
        """Under "A se B: ..." the board of the question before stood for a second with its old lines, went, and only then its own came (2.4 g line 40)."""
        from bie.brain import chhaya_film
        shot = {"vastu": [{"naam": "Pehla", "maan": {"dikhe": 1, "p1": "purani line", "roshan_p": 3}}, {"naam": "Doosra", "maan": {"dikhe": 0, "p1": "", "roshan_p": 0}}, {"naam": "Teer", "maan": {"dikhe": 1, "maan": 5}}],
                "sentences": [{"badlo": [{"thing": "Pehla", "on": "Average", "maan": {"dikhe": 0}}, {"thing": "Doosra", "on": "Average", "maan": {"p1": "v = v₀ + at", "roshan_p": 1}}, {"thing": "Teer", "on": "Average", "maan": {"maan": 9}},
                                         {"thing": "Pehla", "on": "Average", "maan": {"dikhe": 1, "p1": "nayi line"}}, {"thing": "Doosra", "on": "law", "maan": {"dikhe": 1}}]}]}
        chhaya_film.Writer.as_it_opens(chhaya_film.Writer, shot, "Average nikaalo, phir law")
        opens = {x["naam"]: x["maan"] for x in shot["vastu"]}
        self.assertEqual(opens, {"Pehla": {"dikhe": 0, "p1": "purani line", "roshan_p": 3}, "Doosra": {"dikhe": 0, "p1": "v = v₀ + at", "roshan_p": 1}, "Teer": {"dikhe": 1, "maan": 5}})
        self.assertEqual([(b["thing"], b["maan"]) for b in shot["sentences"][0]["badlo"]], [("Teer", {"maan": 9}), ("Pehla", {"dikhe": 1, "p1": "nayi line"}), ("Doosra", {"dikhe": 1})])      # what is seen changes before the learner's eyes

    def test_a_board_stands_there_until_its_first_line_is_said(self):
        """"A se B: B par velocity zero hai, toh v = v₀ + at": nothing at all was on the screen for three seconds (2.4 g line 40)."""
        from bie.brain import chhaya_film
        khaali = lambda *see: {"vastu": [{"naam": "Doosra", "card": "naap.board", "maan": {"dikhe": 0, "p1": "", "p2": "", "roshan_p": 0}}, *see],
                               "sentences": [{"badlo": [{"thing": "Doosra", "on": "Pehle", "maan": {"p1": "v = v₀ + at", "roshan_p": 1}}, {"thing": "Doosra", "on": "law", "maan": {"dikhe": 1}}, {"thing": "Doosra", "on": "yaani", "maan": {"p2": "t = 2 s", "roshan_p": 2}}]}]}
        shot = khaali()
        chhaya_film.Writer.as_it_opens(chhaya_film.Writer, shot, "Pehle zero, phir law, yaani 2 s")
        self.assertEqual(shot["vastu"][0]["maan"], {"dikhe": 1, "p1": "", "p2": "", "roshan_p": 0})      # the line itself is not told before its word
        self.assertEqual([(b["on"], b["maan"]) for b in shot["sentences"][0]["badlo"]], [("law", {"p1": "v = v₀ + at", "roshan_p": 1}), ("yaani", {"p2": "t = 2 s", "roshan_p": 2})])
        shot = khaali({"naam": "Ghadi", "card": "naap.ghadi", "maan": {"dikhe": 1, "pal": 0}})             # something is there: the board comes on its word, as before
        chhaya_film.Writer.as_it_opens(chhaya_film.Writer, shot, "Pehle zero, phir law, yaani 2 s")
        self.assertEqual((shot["vastu"][0]["maan"]["dikhe"], shot["sentences"][0]["badlo"][0]["maan"]), (0, {"dikhe": 1}))


if __name__ == "__main__":
    unittest.main()
