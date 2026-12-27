"""The eye that reads a measuring world from its drawn marks and asks first whether it is the right thing (28 December 2026,
from Astra's Kaam 6: 42 lines of 151 had right numbers on the wrong thing's graph)."""
import copy
import unittest

from bie.brain import chhaya_film, naap_aankh, soch_film, vastu
from bie.brain.saancha import gati
from tests.test_soch_film import COURSE, THINGS, pal


def ball():
    """The same world, the ball's motion in it (x = 8.5 + 2.5 t²)."""
    out = copy.deepcopy(THINGS)
    out[1]["gati"] = "cheez"
    out[0]["maan"].update(x_se=0, x_tak=5, y_se=0, y_tak=80)
    return out


class NaapAankh(unittest.TestCase):
    model = gati.for_heading("2.2", COURSE)

    def world(self, things=THINGS, **chord):
        w = vastu.things(soch_film.duniya(things, self.model))
        if chord:
            vastu.change(w, "Chord", chord)
        return w

    def ask(self, ask, w=None, **more):
        return naap_aankh.dikha(self.model, ask, naap_aankh.readings(w or self.world(), self.model), **more)

    def test_it_reads_the_marks_and_never_the_cards_values(self):
        w = self.world()
        before = naap_aankh.padho(w)
        self.assertEqual([round(x, 3) for x in (before["Chord"]["dhalaan"], before["Average"]["bindu"][0])], [3.92, 3.92])
        self.assertEqual([round(v, 1) for v in before["Δt patti"]["patti"]], [3.0, 5.0])
        self.assertAlmostEqual(before["Daayan"]["bindu"][1], 10, places=1)
        w["Graph"]["card"] = dict(w["Graph"]["card"], naksha=dict(w["Graph"]["card"]["naksha"], Y="0 - unchai / 2"))
        self.assertGreater(abs(naap_aankh.padho(w)["Daayan"]["bindu"][1] - 10), 5)      # the card's own map broken: the eye sees it

    def test_it_says_whose_graph_it_is(self):
        seen = naap_aankh.padho(self.world())
        self.assertEqual(naap_aankh.kiska(self.model, seen["Curve"]), [("gaadi", "x")])
        seen = naap_aankh.padho(self.world(ball()))
        self.assertEqual(naap_aankh.kiska(self.model, seen["Curve"]), [("cheez", "x")])

    def test_right_numbers_on_the_wrong_things_graph_are_stopped(self):
        # 2.2f: the ball's place at 4 s is asked, the car's graph stands there; every number on it is true, of the car
        w = self.world()
        self.assertEqual(chhaya_film.off_the_model(w, self.model), [])                  # what BIE had: it is some motion of 2.2
        self.assertIn("galat cheez: cheez pucha hai, par screen par gaadi hai", self.ask({"x": "cheez", "t": 4}, w))
        self.assertIn("galat cheez", self.ask({"x": "cheez", "t": 4}, w, likhna=False))   # held back or not, it is the wrong thing

    def test_then_the_moment_then_the_number_then_the_side(self):
        self.assertEqual(self.ask({"secant": "gaadi", "t": 4, "dt": 2}), "")
        self.assertEqual(self.ask({"visthapan": "gaadi", "t": [3, 5]}), "")
        self.assertIn("doosra pal", self.ask({"v": "gaadi", "t": 4}))                     # a chord 2 s wide is not the moment
        self.assertEqual(self.ask({"v": "gaadi", "t": 4}, self.world(gap=0)), "")         # its limit is
        self.assertIn("doosra pal", self.ask({"secant": "gaadi", "t": 4, "dt": 1}))
        things = [{"naam": "Teer", "card": "naap.teer", "gati": "minus", "maan": {"maan": 24, "per": 0.5, "naam": "v", "ikai": "m/s", "ank": 1}},
                  {"naam": "Sui", "card": "naap.meter", "gati": "minus", "maan": {"maan": 24, "tak": 60, "kadam": 10, "ikai": "m/s"}}]
        w = vastu.things({"tasveer": "neela", "cheezein": [{k: v for k, v in x.items() if k != "gati"} for x in things]})
        seen = naap_aankh.readings(w, self.model, {"Teer": "minus", "Sui": "minus"})
        self.assertEqual(naap_aankh.dikha(self.model, {"chaal": "minus", "t": 5}, seen), "")   # the meter: 24, with no side
        self.assertIn("nahi dikha", naap_aankh.dikha(self.model, {"v": "minus", "t": 5}, seen))

    def test_a_number_held_back_is_not_already_written(self):
        w = self.world()
        vastu.change(w, "Tikona", {"dikhe": 1})
        ask = {"visthapan": "gaadi", "t": [3, 5]}
        self.assertIn("jawab pehle dikh gaya", self.ask(ask, w, likhna=False))
        self.assertEqual(self.ask({"x": "gaadi", "t": 4}, w, likhna=False), "")

    def test_a_bars_seconds_are_no_answer_to_a_speed(self):
        things = [x for x in THINGS if x["naam"] in ("Graph", "Curve", "Chord", "Δt patti")]
        w = vastu.things(soch_film.duniya(things, self.model))
        vastu.change(w, "Chord", {"gap": 3.84})                                            # "Δt = 3.84 s" stands on the screen
        self.assertIn("doosra pal", self.ask({"v": "gaadi", "t": 4}, w))

    def test_the_step_that_makes_a_film_form_reads_it_back(self):
        rows = [{"n": 1, "pal": [pal("position", "Baayan", "chamakna")], "maan": [{"kya": "x(3)", "puch": {"x": "gaadi", "t": 3}}]},
                {"n": 2, "pal": [pal("gola", "Curve", "chamakna")], "maan": [{"kya": "x(4)", "puch": {"x": "cheez", "t": 4}, "screen": False}]}]
        texts = ["Yeh position dekho", "Ab gola dekho"]
        self.assertEqual(soch_film.banao(THINGS, rows[:1], texts, self.model)["rok"], [])
        self.assertEqual(soch_film.banao(THINGS, rows, texts, self.model)["rok"],
                         ["line 2: galat cheez: cheez pucha hai, par screen par gaadi hai"])
        with self.assertRaises(ValueError):                                                # a thing nobody has: never the last one instead
            soch_film.banao([dict(THINGS[0]), dict(THINGS[1], gati="gola")], [], [], self.model)

    def test_a_scale_that_is_not_even_is_not_read(self):
        self.assertEqual(naap_aankh._scale([(0, 0), (1, 10), (2, 40)]), {})
        self.assertAlmostEqual(naap_aankh._scale([(0, 0), (1, 10), (2, 20)])["f"](1.5), 15)

    def test_no_right_scene_of_any_motion_is_stopped(self):
        for name in gati.sab():
            model = gati.lao(name)
            for cheez in model["gati"]:
                pieces = gati.tukde(model, cheez)
                if len(pieces) != 1 or len(pieces[0][2]) > 4 or float(pieces[0][1]) > 1000:
                    continue
                a, b = float(pieces[0][0]), float(pieces[0][1])
                t, gap = round(a + (b - a) * 0.5, 4), round((b - a) * 0.2, 4)
                ys = [naap_aankh._poly(model, cheez, "x", a + (b - a) * i / 20) for i in range(21)]
                step = soch_film.tak_kadam(min(ys), max(ys) + 1)
                things = [{"naam": "Graph", "card": "naap.graph", "maan": {"x_se": a, "x_tak": b, "y_se": (min(ys) // step) * step,
                                                                          "y_tak": (max(ys) // step + 1) * step, "dikhe": 1}},
                          {"naam": "Curve", "card": "naap.vakra", "par": "Graph", "gati": cheez, "maan": {"dikhe": 1}},
                          {"naam": "Chord", "card": "naap.jeeva", "par": "Graph", "maan": {"beech": t, "gap": gap, "lamba": gap, "ank": 0, "dikhe": 1}}]
                seen = naap_aankh.readings(vastu.things(soch_film.duniya(things, model)), model)
                self.assertEqual(naap_aankh.dikha(model, {"secant": cheez, "t": t, "dt": gap}, seen), "", (name, cheez))


if __name__ == "__main__":
    unittest.main()
