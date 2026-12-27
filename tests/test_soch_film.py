"""The film form of a measuring world, written by code from the soch (NIYAM TG-10; the faisla-patra of 4 December 2026: the AI
says which thing, what and on which word; code works out where, how much and how)."""
import unittest

from bie.brain import soch_film, vastu
from bie.brain.saancha import gati

COURSE = "Class 11 Physics (NCERT), Chapter 2"
G = "Graph"
THINGS = [
    {"naam": G, "card": "naap.graph", "maan": {"x_se": 2, "x_tak": 6, "y_se": 0, "y_tak": 20, "x_naam": "t (s)", "y_naam": "x (m)", "dikhe": 1}},
    {"naam": "Curve", "card": "naap.vakra", "par": G, "gati": "gaadi", "maan": {"dikhe": 1}},
    {"naam": "Chord", "card": "naap.jeeva", "par": G, "maan": {"beech": 4, "gap": 2, "lamba": 0.5, "ank": 0, "dikhe": 1}},
    {"naam": "Baayan", "card": "naap.bindu", "par": G, "saath": "Chord", "kahan": "pehla", "maan": {"naam": "P₁", "dikhe": 1}},
    {"naam": "Daayan", "card": "naap.bindu", "par": G, "saath": "Chord", "kahan": "doosra", "maan": {"naam": "P₂", "dikhe": 1}},
    {"naam": "Tikona", "card": "naap.tikona", "par": G, "saath": "Chord", "maan": {}},
    {"naam": "Δt patti", "card": "naap.patti", "par": G, "saath": "Chord", "maan": {"naam": "Δt", "ikai": "s", "dikhe": 1}},
    {"naam": "Naap", "card": "naap.rekha", "maan": {"naam": "average (m/s)", "dikhe": 1}},
    {"naam": "Average", "card": "naap.bindu", "par": "Naap", "saath": "Chord", "kahan": "slope", "maan": {"dikhe": 1}},
]


def pal(word, thing, act, seen="", **tak):
    return dict({"shabd": word, "cheez": thing, "kriya": act, "dikhe": seen}, **({"tak": tak} if tak else {}))


class SochFilm(unittest.TestCase):
    model = gati.for_heading("2.2", COURSE)

    def world(self, rows=()):
        return vastu.things(soch_film.duniya(THINGS, self.model, rows))

    def test_one_change_moves_everything_that_follows_it(self):
        # 2.2d, line 20: the AI typed the triangle from 3.2 to 7.04 m; the motion gives 3.43 to 7.29
        w = self.world()
        vastu.change(w, "Chord", {"gap": 1})
        got = lambda name, *props: [round(w[name]["maan"][p], 6) for p in props]
        self.assertEqual(got("Tikona", "x1", "y1", "x2", "y2"), [3.5, 3.43, 4.5, 7.29])
        self.assertEqual(got("Baayan", "maan", "uncha") + got("Daayan", "maan", "uncha"), [3.5, 3.43, 4.5, 7.29])
        self.assertEqual(got("Δt patti", "shuru", "lambai"), [3.5, 1])
        self.assertEqual(got("Average", "maan"), [3.86])
        vastu.change(w, "Chord", {"gap": 0})             # the limit itself: no division by the gap
        self.assertEqual(got("Average", "maan"), [3.84])

    def test_the_numbers_agree_with_the_motion_everywhere(self):
        w = self.world()
        for gap in (2, 1.3, 0.5, 0.01):
            vastu.change(w, "Chord", {"gap": gap})
            true = gati.nikalo(self.model, {"secant": "gaadi", "t": 4, "dt": gap})
            self.assertAlmostEqual(w["Average"]["maan"]["maan"], float(true), places=6)
            self.assertAlmostEqual(w["Daayan"]["maan"]["uncha"], float(gati.x(self.model, "gaadi", 4 + gap / 2)), places=6)

    def test_the_world_stands_in_the_picture_and_a_scale_shows_every_value_its_dot_reads(self):
        rows = [{"n": 1, "pal": [pal("chhota", "Chord", "aana-jaana", gap=0.1)]}]
        w = self.world(rows)
        self.assertEqual((vastu.outside(w), vastu.crowded(w)), ([], []))
        self.assertLess(w["Naap"]["maan"]["se"], 3.8402)
        self.assertGreater(w["Naap"]["maan"]["tak"], 3.92)

    def lines(self, texts, rows):
        got, report = soch_film.lines({}, soch_film.duniya(THINGS, self.model, rows), rows, texts)
        self.assertEqual(report, [])
        return got

    def test_a_moment_becomes_the_film_forms_word(self):
        texts = ["Ab gap ghataakar 1 s karo aur slope dekho", "Ab slope hata do"]
        rows = [{"n": 1, "pal": [pal("ghataakar", "Δt patti", "bharna-khaali", gap=1), pal("slope", "Tikona", "naapna", "likha aaye “slope”")]},
                {"n": 2, "pal": [pal("hata", "Tikona", "mitna")]}]
        got = self.lines(texts, rows)
        self.assertEqual(got["1"][0], {"badlo": "Chord", "maan": {"gap": 1}, "shabd": "ghataakar"})    # what the bar follows changes
        self.assertEqual(got["1"][1], {"badlo": "Tikona", "maan": {"dikhe": 1}, "shabd": "slope"})
        self.assertIn({"likho": "slope", "par": "Tikona", "shabd": "slope"}, got["1"])
        self.assertEqual(got["2"], [{"badlo": "Tikona", "maan": {"dikhe": 0}, "shabd": "hata"}])

    def test_a_number_held_back_is_not_written_until_the_voice_says_it(self):
        texts = ["Gap ko 0.1 s karo", "Average 3.8402 m/s nikla"]
        rows = [{"n": 1, "pal": [pal("karo", "Chord", "aana-jaana", gap=0.1)], "maan": [{"kya": "slope", "likho": "3.8402 m/s", "screen": False}]},
                {"n": 2, "pal": [pal("Average", "Average", "naapna")]}]
        got = self.lines(texts, rows)
        self.assertIn({"badlo": "Average", "maan": {"ank": 0}, "shabd": "karo"}, got["1"])
        self.assertIn({"badlo": "Average", "maan": {"ank": 1}, "shabd": "Average"}, got["2"])

    def test_names_of_two_ends_that_meet_go_and_come_back(self):
        texts = ["Gap ko 0.1 s karo", "Ab wapas 2 s karo"]
        rows = [{"n": 1, "pal": [pal("karo", "Chord", "aana-jaana", gap=0.1)]}, {"n": 2, "pal": [pal("wapas", "Chord", "aana-jaana", gap=2)]}]
        got = self.lines(texts, rows)
        self.assertIn({"badlo": "Baayan", "maan": {"naam": ""}, "shabd": "karo"}, got["1"])
        self.assertIn({"badlo": "Baayan", "maan": {"naam": "P₁"}, "shabd": "wapas"}, got["2"])

    def test_going_nearer_changes_the_window_and_comes_back(self):
        texts = ["Zoom karo", "Phir poora dekho"]
        rows = [{"n": 1, "pal": [pal("Zoom", "Baayan", "roop badalna", zoom=10)]}, {"n": 2, "pal": [pal("poora", "Baayan", "roop badalna", zoom=1)]}]
        got = self.lines(texts, rows)
        near = next(e["maan"] for e in got["1"] if e["badlo"] == G)
        self.assertLessEqual(near["x_tak"] - near["x_se"], 0.6)
        self.assertLess(near["x_se"], 3)
        self.assertGreater(near["x_tak"], 3)
        self.assertIn({"badlo": "Chord", "maan": {"lamba": round((near["x_tak"] - near["x_se"]) * 0.36, 6), "dikhe": 0}, "shabd": "Zoom"}, got["1"])
        self.assertEqual({k: v for k, v in next(e["maan"] for e in got["2"] if e["badlo"] == G).items() if k in ("x_se", "x_tak")}, {"x_se": 2.0, "x_tak": 6.0})

    def test_what_it_cannot_do_it_says(self):
        rows = [{"n": 1, "pal": [pal("rail", "Rail", "dikhna")]}]
        _, report = soch_film.lines({}, soch_film.duniya(THINGS, self.model, rows), rows, ["Yeh rail hai"])
        self.assertIn("is not a measuring thing", report[0])
        with self.assertRaises(ValueError):                  # a motion in pieces is not one curve of the card's kind
            soch_film.motion(self.model, "khambagaadi")

    def test_a_step_is_one_a_reader_counts_in(self):
        self.assertEqual([soch_film.tak_kadam(*x) for x in ((0, 20), (2, 6), (3.8, 4.2), (0, 1000))], [2, 0.5, 0.05, 100])


if __name__ == "__main__":
    unittest.main()
