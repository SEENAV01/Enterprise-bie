"""A run of forces laid out in cards (bie/brain/bal_drishya.py): all of it at one moment, nothing on top of anything."""
import json
import unittest

from bie.brain import bal_drishya, vastu
from bie.brain.saancha import bal
from tests.test_bal import farsh, model, vazan


def at(world, t):
    vastu.change(world, bal_drishya.GHADI, {"pal": t})
    return {k: x["maan"] for k, x in world.items()}


class Drishya(unittest.TestCase):
    def test_the_ball_its_arrow_and_its_energies_are_at_one_moment(self):
        m = model(2.6, {"gend": {"mass": 2, "jagah": [0, 5], "r": 0.2}}, vazan("gend"), [farsh("gend", uchhal=0.7)])
        world, run = vastu.things(bal_drishya.drishya(m, {"khambe": {"kya": "urja", "garmi": True}, "teer": [{"kiska": "gend", "kya": "chaal"}]})), bal.chalao(m)
        whole = 2 * 10 * 5
        for t in (0, 0.5, 0.9, 1.3, 2.0, 2.6):
            now, y, v = at(world, t), *(bal.nikalo(run, {"kya": k, "kiska": "gend", "disha": "y", "t": t})["value"] for k in ("jagah", "chaal"))
            self.assertAlmostEqual(now["gend"]["y"], y, places=2)
            self.assertAlmostEqual(now["gend chaal"]["maan"], v, places=2)
            self.assertAlmostEqual(now["Khambe"]["a"], v * v, delta=0.1)
            self.assertAlmostEqual(now["Khambe"]["b"], 20 * y, delta=0.1)
            self.assertAlmostEqual(sum(now["Khambe"][k] for k in "abc"), whole, delta=0.1)      # one goes down, another up, and the whole stays
            self.assertEqual((vastu.outside(world), vastu.crowded(world)), ([], []), t)

    def test_a_hit_moves_momentum_from_one_to_the_other(self):
        m = model(3, {"A": {"mass": 2, "r": 0.3, "jagah": [-3, 0.3], "chaal": [3, 0]}, "B": {"mass": 1, "r": 0.3, "jagah": [1, 0.3], "chaal": [-1, 0]}}, vazan("A", "B"),
                  [farsh("A"), farsh("B"), {"id": "t", "kism": "takkar", "kisne": "A", "kispar": "B", "uchhal": 1}])
        spec = bal_drishya.drishya(m, {"khambe": {"kya": "momentum"}, "teer": [{"kiska": i, "kya": "chaal"} for i in "AB"], "cheez": {"A": {"naam": "2 kg"}, "B": {"naam": "1 kg"}}})
        world = vastu.things(spec)
        before, after = (dict(at(world, t)["Khambe"]) for t in (0.4, 2.0))
        self.assertAlmostEqual(before["a"], 6, places=3)
        self.assertAlmostEqual(before["b"], -1, places=3)
        self.assertAlmostEqual(after["a"] + after["b"], 5, places=3)
        self.assertEqual((before["naam1"], before["rang1"]), ("2 kg", world["A"]["maan"]["rang"]))
        self.assertEqual(world["Maidan"]["maan"]["ank_x"], 1)      # it only goes along: the scale lies along the ground
        numbers = [x for x in spec["cheezein"] if x["card"] == "naap.ank"]
        self.assertEqual([x["maan"]["naam"] for x in numbers], ["2 kg: v", "1 kg: v"])
        for t in (0, 0.7, 1.5, 3):
            at(world, t)
            self.assertEqual((vastu.outside(world), vastu.crowded(world)), ([], []), t)

    def test_a_throw_shows_the_parts_of_its_velocity_and_its_marks_are_equal_times_apart(self):
        m = model(2, {"gend": {"chaal": [8, 10]}}, vazan("gend"))
        world = vastu.things(bal_drishya.drishya(m, {"raah": ["gend"], "chhaap": 0.25, "teer": [{"kiska": "gend", "kya": "chaal", "hisse": True}]}))
        now = at(world, 1.0)
        self.assertAlmostEqual(now["gend chaal x"]["maan"], 8, places=4)
        self.assertAlmostEqual(now["gend chaal y"]["maan"], 0, places=4)      # at the top only its forward part is left
        self.assertAlmostEqual(now["gend chaal"]["disha"], 0, places=3)
        way = world["gend ka raasta"]
        marks = [g["at"][0] for g in vastu.draw(way["card"], way["maan"], vastu._chain(world, way)[3]) if g["kind"] == "circle"]
        self.assertEqual(len(marks), 5)
        self.assertAlmostEqual(marks[1] - marks[0], marks[4] - marks[3], places=6)

    def test_a_whole_goes_where_its_pieces_come(self):
        m = model(3, {"goli": {"mass": 3, "chaal": [8, 18], "toot": {"pal": 1.5, "naam": ["p", "q"], "hissa": 1 / 3, "urja": 120, "disha": [1, 1]}}}, vazan("goli"))
        world = vastu.things(bal_drishya.drishya(m, {"raah": ["goli", "p", "q"], "chhaap": 0.25}))
        self.assertEqual([at(world, 1.4)[k]["dikhe"] for k in ("goli", "p", "q")], [1, 0, 0])
        self.assertEqual([at(world, 1.6)[k]["dikhe"] for k in ("goli", "p", "q")], [0, 1, 1])
        self.assertEqual(world["p ka raasta"]["maan"]["se"], 1.5)
        self.assertEqual(at(world, 3)["goli ka raasta"]["tak"], 1.5)

    def test_a_force_that_ends_leaves_no_arrow(self):
        m = model(3, {"p": {"r": 0.5, "phail": 0.5, "jagah": [0, 0.5], "chaal": [4, 0]}}, vazan("p"), [farsh("p", pakad=0.4, ghisav=0.2)])
        world = vastu.things(bal_drishya.drishya(m, {"teer": [{"kiska": "p", "kya": "bal", "kaunsa": "ragad", "naam": "friction"}], "khambe": {"kya": "urja", "garmi": True}}))
        self.assertEqual([at(world, t)["p bal ragad"]["dikhe"] for t in (0.3, 2)], [1, 0])
        self.assertEqual(world["Khambe"]["maan"]["naam2"], "heat")      # its height does not change: no bar for what stays

    def test_what_does_not_move_here_is_said(self):
        with self.assertRaises(bal.Galat):
            bal_drishya.drishya(model(1, {"gend": {}}, vazan("gend")), {"cheez": {"patthar": {}}})
        self.assertLess(len(json.dumps(bal_drishya.drishya(model(1, {"gend": {}}, vazan("gend"))))), 4000)      # a run is a few numbers, not a recording


if __name__ == "__main__":
    unittest.main()
