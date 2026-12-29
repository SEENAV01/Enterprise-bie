"""Gati: one motion, every view (bie/brain/saancha/gati.py; Physics, NCERT keph102; Navin, 24 December 2026)."""
import copy
import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain.saancha import gati  # noqa: E402
if str(ROOT / "tests") not in sys.path:
    sys.path.insert(0, str(ROOT / "tests"))
import claude_gati  # noqa: E402


def setUpModule():          # Claude's models of 2.1 and 2.2 (tests/claude_gati.py)
    claude_gati.start()


def tearDownModule():
    claude_gati.stop()


def model(**gati_of):
    return {"schema": gati.SCHEMA, "ikai": {"x": "m", "t": "s"}, "cheezein": {c: {"naam": c} for c in gati_of},
            "gati": gati_of, "kitab": []}


class AModelWrittenAgain(unittest.TestCase):
    """Job ph19-saancha-21-sthir (26 December 2026): 2.1's model written again gave every scene its station and left out 18
    of the 69 facts the held one had, the Earth's among them."""

    def test_what_the_held_model_knew_comes_back_with_its_things(self):
        fact = lambda kya, kitna, nikalo, ikai="m": {"kya": kya, "kitna": kitna, "ikai": ikai, "kahan": "2.1-k1 line 1", "nikalo": nikalo}
        run = lambda v: [{"t": [0, 10], "x0": "0", "v0": v, "a": "0"}]
        old = dict(model(train=run("20"), gend=run("3"), dharti=run("30000")), likha=[
            fact("train 5 s mein", "100", {"x": "train", "t": 5}), fact("gend 2 s mein", "6", {"x": "gend", "t": 2}),
            fact("Earth 1 s mein", "30000", {"x": "dharti", "t": 1})])
        new = dict(model(rail=run("20"), gend=run("4")), likha=[fact("gend ab", "8", {"x": "gend", "t": 2})], drishya=[])
        whole = gati.milao(new, old)
        self.assertEqual(gati.mel(old, whole)["facts"], [3, 3])
        self.assertEqual(gati.jaanch(whole), [])
        self.assertEqual(sorted(whole["gati"]), ["dharti", "gend", "gend_pehle", "rail"])       # the train is the new "rail"
        self.assertEqual(whole["likha"][0]["kya"], "gend ab")                                 # the new model's own stand
        self.assertNotIn("dharti", new["gati"])                                               # and it is not changed itself


class WhatTheScriptSays(unittest.TestCase):
    """2.4's model knew the book's ball and ruler and was whole and true; the script's own braking car was nowhere in it (28 December 2026)."""
    lines = {"9.9-k1": ["Bus 12 m lambi hai aur 5 m/s se chali.", "10 second mein woh 50 metre gayi.", "Yeh table 2.1 mein hai."],
             "9.9-k2": ["Ab wahi bus 36 km/h se chale, toh 100 m jaayegi.", "Suraj ki roshni 8 minute mein aati hai.", "Isme 3 log baithe hain."]}

    def test_the_numbers_no_motion_gives_are_named_by_line(self):
        m = model(bus=[{"t": [0, 10], "x0": "0", "v0": "5", "a": "0"}])
        m["cheezein"]["bus"]["lambai"] = "12"
        m["likha"] = [{"kya": "10 second mein", "kitna": "50", "ikai": "m", "kahan": "9.9-k1 line 2", "nikalo": {"doori": "bus", "t": [0, 10]}}]
        self.assertEqual(gati.chhoote(m, self.lines), {"9.9-k2 line 2": ["8 minute"], "9.9-k2 line 1": ["100 m"]})      # 36 km/h is 10, a number of this model

    def test_with_no_model_every_such_line_is_named_and_a_count_of_people_is_not(self):
        self.assertEqual(sorted(gati.chhoote(None, self.lines)), ["9.9-k1 line 1", "9.9-k1 line 2", "9.9-k2 line 1", "9.9-k2 line 2"])


class OneMotion(unittest.TestCase):
    def test_the_books_limit_table_comes_back_exactly(self):
        m = model(kan=[{"t": [0, 6], "x": ["0", "0", "0", "0.08"]}])
        rows = gati.secant_table(m, "kan", 4)
        self.assertEqual([r[-1] for r in rows], [F("3.92"), F("3.86"), F("3.845"), F("3.8402"), F("3.840002")])
        self.assertEqual(rows[0][1:6], [3, 5, F("2.16"), F("10"), F("7.84")])
        self.assertEqual(gati.v(m, "kan", 4), F("3.84"))

    def test_example_2_1(self):
        m = model(gaadi=[{"t": [0, 5], "x": ["8.5", "0", "2.5"]}])
        self.assertEqual(gati.v(m, "gaadi", 0), 0)
        self.assertEqual(gati.v(m, "gaadi", 2), 10)
        self.assertEqual(gati.nikalo(m, {"ausat_v": "gaadi", "t": [2, 4]}), 15)
        self.assertEqual(gati.a(m, "gaadi", 3), 5)

    def test_a_ball_thrown_up_from_a_building(self):
        m = model(gend=[{"t": [0, 5], "x0": 25, "v0": 20, "a": -10}])
        self.assertAlmostEqual(gati.nikalo(m, {"ucchtam": "gend"}), 45)
        self.assertAlmostEqual(gati.nikalo(m, {"rukna": "gend"}), 2)
        self.assertAlmostEqual(gati.nikalo(m, {"kab": "gend", "x": 0}), 5)
        self.assertEqual(gati.x(m, "gend", 5), 0)

    def test_the_tired_mans_walk_speed_against_velocity(self):
        m = model(aadmi=[{"t": [0, "1/2"], "x0": 0, "v0": 5, "jhatka": True},
                         {"t": ["1/2", "5/6"], "v0": "-7.5", "jhatka": True}])
        m["ikai"] = {"x": "km", "t": "h"}
        self.assertEqual(gati.nikalo(m, {"ausat_v": "aadmi", "t": [0, "1/2"]}), 5)
        self.assertEqual(gati.nikalo(m, {"ausat_v": "aadmi", "t": [0, "5/6"]}), 0)
        self.assertEqual(gati.nikalo(m, {"ausat_chaal": "aadmi", "t": [0, "5/6"]}), 6)
        self.assertEqual(gati.nikalo(m, {"ausat_v": "aadmi", "t": [0, "2/3"]}), F("1.875"))
        self.assertEqual(gati.nikalo(m, {"ausat_chaal": "aadmi", "t": [0, "2/3"]}), F("5.625"))
        self.assertEqual(gati.jaanch(m), [])

    def test_relative_velocity(self):
        kmh = F(5, 18)
        m = model(van=[{"t": [0, 1], "x0": 0, "v0": 30 * kmh}], car=[{"t": [0, 1], "x0": 0, "v0": 192 * kmh}],
                  goli=[{"t": [0, 1], "x0": 0, "v0": 150 + 30 * kmh}])
        self.assertEqual(gati.nikalo(m, {"sapeksh_v": ["goli", "car"], "t": "0.5"}), 105)

    def test_graph_points_come_from_the_same_motion(self):
        m = model(kan=[{"t": [0, 4], "x": ["0", "0", "0", "0.08"]}])
        pts = gati.namune(m, "kan", 5)
        self.assertEqual([p[0] for p in pts], [0, 1, 2, 3, 4])
        self.assertAlmostEqual(pts[-1][1], 5.12)
        self.assertAlmostEqual(pts[-1][2], 3.84)


class TheCheck(unittest.TestCase):
    def test_a_whole_model_with_the_books_numbers_passes(self):
        m = model(kan=[{"t": [0, 6], "x": ["0", "0", "0", "0.08"]}])
        m["kitab"] = [{"kya": "v at t = 4 s", "kitna": "3.84", "ikai": "m/s", "kahan": "p002-i1", "nikalo": {"v": "kan", "t": 4}}]
        self.assertEqual(gati.jaanch(m), [])
        self.assertEqual(gati.kitab_rows(m)[0][:3], ["v at t = 4 s", "3.84", 3.84])

    def test_each_fault_is_told(self):
        base = model(kan=[{"t": [0, 2], "x0": 0, "v0": 1}, {"t": [2, 4], "a": 1}])
        self.assertEqual(gati.jaanch(base), [])
        faults = {
            "x jumps": lambda m: m["gati"]["kan"][1].update(x0=9),
            "v jumps": lambda m: m["gati"]["kan"][1].update(v0=5),
            "do not join": lambda m: m["gati"]["kan"][1].update(t=[3, 4]),
            "unit of x": lambda m: m["ikai"].pop("x"),
            "has no motion": lambda m: m["cheezein"].update(doosra={"naam": "doosra"}),
            "the motion gives": lambda m: m["kitab"].append({"kya": "x at 4", "kitna": 7, "kahan": "p1", "nikalo": {"x": "kan", "t": 4}}),
            "but not where": lambda m: m["kitab"].append({"kya": "x at 4", "kitna": 6, "nikalo": {"x": "kan", "t": 4}}),
            "cannot work it out": lambda m: m["kitab"].append({"kya": "x at 9", "kitna": 1, "kahan": "p1", "nikalo": {"x": "kan", "t": 9}}),
        }
        for words, fault in faults.items():
            m = copy.deepcopy(base)
            fault(m)
            wrong = gati.jaanch(m)
            self.assertTrue(any(words in w for w in wrong), (words, wrong))

    def test_a_right_number_in_a_wrong_unit_is_told(self):
        """Astra's challenge of 27 December 2026: 2.4's "2 s" written as "2 kg" passed."""
        import copy
        model = copy.deepcopy(gati.lao("keph102_2_4"))
        model["kitab"][0]["ikai"] = "kg"
        self.assertTrue(any("its unit is kg; this quantity is in s" in x for x in gati.jaanch(model)), gati.jaanch(model))
        model["kitab"][0].pop("ikai")
        self.assertTrue(any("not said" in x for x in gati.jaanch(model)))
        self.assertEqual({gati._ikai(u) for u in ("m/s²", "m s⁻²", "m/s^2", "m s-2", "m/s/s")}, {"m/s2"})
        self.assertEqual(gati._ikai("m s⁻¹"), gati._ikai("m/s"))
        self.assertNotEqual(gati._ikai("km/h"), gati._ikai("m/s"))

    def test_a_small_number_is_held_to_its_own_size(self):
        """0.0384 m was let off by a hundredth of a metre, a quarter of itself; now by 1 % or half its last place."""
        fact = lambda kitna, **more: gati._gap_ok(dict({"kitna": kitna}, **more), gati.num(kitna), abs(gati.num("0.03840002") - gati.num(kitna)))
        self.assertTrue(fact("0.0384"))
        self.assertTrue(fact("0.04"))                      # what 0.0384 rounds to
        self.assertFalse(fact("0.045"))
        self.assertTrue(fact("0.045", chhoot="0.01"))      # the fact's own word still counts

    def test_an_average_acceleration_is_asked_for_by_name(self):
        import json
        m = json.loads((gati.HERE / "keph102_2_3.json").read_text(encoding="utf-8"))         # BIE's own: a car, 0 to 100 km per ghanta in 10 s
        ask = {"ausat_a": "car", "t": [0, 10]}
        self.assertEqual((gati.nikalo(m, ask), gati.ikai_of(m, ask)), (F(25, 9), "m/s²"))
        self.assertNotEqual(gati.a(m, "car", 0), F(25, 9))                                    # its pull is stronger at the start

    def test_an_idealised_kink_is_allowed_only_when_marked(self):
        m = model(kan=[{"t": [0, 1], "x0": 0, "v0": 2}, {"t": [1, 2], "v0": -1, "jhatka": True}])
        self.assertEqual(gati.jaanch(m), [])

    def test_every_saved_model_passes(self):
        import json
        for name in gati.sab():                       # the saved models themselves (BIE's own for 2.1 and 2.2)
            with self.subTest(name):
                model = json.loads((gati.HERE / f"{name}.json").read_text(encoding="utf-8"))
                self.assertEqual(gati.jaanch(model), [])
                self.assertEqual(gati.drishya_problems(model), [])


class WrittenByBIE(unittest.TestCase):
    def test_each_number_names_its_real_line_and_two_models_are_compared(self):
        m = gati.lao("keph102_2_1")
        lines = {"2.1-k6": ["a"] * 12, "2.1-k8": ["b"] * 10}                     # its sentences, as the writer counts them
        self.assertEqual(gati.kahan_problems(m, lines, []), [])
        self.assertTrue(gati.kahan_problems(m, {"2.1-k6": ["a"] * 12}, []))          # k8 is not in this script
        other = copy.deepcopy(m)
        other["likha"] = other["likha"][:4]
        other["likha"][0]["kitna"] = "-20"                                         # km per ghanta written as m/s
        self.assertEqual(gati.mel(m, other)["facts"], [3, 6])
        self.assertEqual(gati.mel(m, other)["naye"], 1)


if __name__ == "__main__":
    unittest.main()


class Heading21(unittest.TestCase):
    """Heading 2.1's own examples (its passed script, job ph3f): two trains side by side and a long train on a bridge."""

    def test_the_script_numbers_agree_with_the_motion(self):
        m = gati.lao("keph102_2_1")
        self.assertEqual(gati.jaanch(m), [])
        self.assertEqual(gati.nikalo(m, {"sapeksh_v": ["bagal", "apni"], "t": 0}) * F(36, 10), -20)    # km per ghanta
        self.assertEqual(gati.nikalo(m, {"sapeksh_v": ["ulti", "apni"], "t": 0}) * F(36, 10), -180)
        self.assertEqual(gati.nikalo(m, {"pichhla_sira": "pul_train", "t": 20}), -200)   # the last coach, 200 m short
        self.assertEqual(gati.nikalo(m, {"pichhla_sira": "pul_train", "t": 50}), 400)    # off the bridge at 50 s
        self.assertEqual(gati.lambai(m, "pul_train"), 600)

    def test_a_wrong_number_in_the_script_is_named(self):
        m = copy.deepcopy(gati.lao("keph102_2_1"))
        m["likha"][2]["kitna"] = "25"
        self.assertEqual(gati.jaanch(m), ['"engine pul ke us paar (400 m) pahunchta hai": 2.1-k8 line 6 says 25 s, the motion gives 20'])


class AMotionTheFilmAdds(unittest.TestCase):
    """``gati_aur``: 2.3 speaks of a graph that comes down, has a lowest point and goes up; its model has no such motion, and a rule that
    only knew the model made the writer put another thing's curve there."""
    NAYI = {"laut_aayi": {"naam": "paas aakar lauti cheez", "t": [0, 6], "x0": "4.5", "v0": "-3", "a": "1"}}

    def test_a_shape_the_model_has_not_joins_it_for_this_film(self):
        m = gati.lao("keph102_2_3")
        got, wrong = gati.jodo(m, self.NAYI)
        self.assertEqual((wrong, got["apni"], gati.shakl(got, "laut_aayi")), ([], ["laut_aayi"], ((-1, 1), (1,))))
        self.assertEqual(gati.nikalo(got, {"x": "laut_aayi", "t": 3}), 0)
        self.assertNotIn("laut_aayi", m["gati"])                                  # the heading's own model is as it was
        self.assertEqual(gati.jodo(got, self.NAYI), (got, []))                    # asked for twice, it is there once
        none, why = gati.jodo(None, self.NAYI)               # a heading with no motion gives a curve by its points
        self.assertIsNone(none)
        self.assertIn("by its points", why[0])

    def test_one_it_has_is_asked_for_by_name_and_a_wrong_one_is_told(self):
        m = gati.lao("keph102_2_3")
        for aur, said in (({"nayi": {"naam": "tez", "t": [0, 6], "x0": 1, "v0": 2, "a": 1}}, "ramp_a"),        # the ramp's ball with other numbers
                          ({"nayi": {"naam": "phenki", "t": [0, 5], "x0": 0, "v0": 20, "a": -10}}, "upar_gend"),
                          ({"car": self.NAYI["laut_aayi"]}, "has a thing of this name"), ({"nayi": {"naam": "x", "t": [3, 1]}}, "its key in small letters"),
                          ({"nayi": 7}, "its key in small letters"), ([1], "an object of at most"), ({f"n{i}x": self.NAYI["laut_aayi"] for i in range(4)}, "an object of at most")):
            got, wrong = gati.jodo(m, aur)
            self.assertEqual(got, m)
            self.assertIn(said, " ".join(wrong))

    def test_a_film_carries_its_own_motion_to_the_check_of_its_curves(self):
        from bie.brain import chhaya_film, vastu
        curve = {"cheezein": [{"naam": "Axes", "card": "naap.graph", "x": 50, "y": 60, "maan": {"x_se": 0, "x_tak": 6, "y_se": 0, "y_tak": 5}},
                              {"naam": "Curve", "card": "naap.vakra", "par": "Axes", "maan": {"se": 0, "tak": 6}}]}
        world = vastu.things(curve)
        names = world["Curve"]["card"]["sach"]["poly"]
        world["Curve"]["maan"].update(zip(names, (4.5, -3, 0.5, *[0] * (len(names) - 3))))
        self.assertIn("no motion of the heading's model", " ".join(chhaya_film.off_the_model(world, chhaya_film.motions({"heading": "2.3"}))))
        self.assertEqual(chhaya_film.off_the_model(world, chhaya_film.motions({"heading": "2.3", "gati_aur": self.NAYI})), [])
