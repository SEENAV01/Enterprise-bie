"""Bal: what pushes and pulls gives how things move. The models here are Claude's own small ones; each answer is worked out by a
formula in the test, never written in the model."""
import copy
import unittest
from math import acos, cos, hypot, pi, radians, sin, sqrt

from bie.brain.saancha import bal

G = 10.0


def model(T, cheezein, forces=(), lagaav=(), **more):
    things = {"zameen": {"thos": True}, **{k: (dict({"mass": 1.0, "jagah": [0, 0], "chaal": [0, 0]}, **v) if not v.get("thos") else v) for k, v in cheezein.items()}}
    return dict({"schema": bal.SCHEMA, "T": T, "kahan_se": "zameen par", "cheezein": things, "bal": list(forces), "lagaav": list(lagaav)}, **more)


def vazan(*who, g=G):
    return [{"id": f"w_{i}", "kism": "vazan", "kisne": "zameen", "kispar": i, "g": [0, -g]} for i in who]


def farsh(who, **more):
    return dict({"id": f"farsh_{who}", "kism": "satah", "kisne": "zameen", "kispar": who, "n": [0, 1]}, **more)


def ask(m, **puch):
    return bal.nikalo(m if isinstance(m, bal.Chaal) else bal.chalao(m), puch)["value"]


class Bal(unittest.TestCase):
    def true(self, m):
        self.assertEqual(bal.jaanch(m), [])
        return bal.chalao(m)

    def test_a_ball_thrown_up_stops_at_the_top_and_comes_back(self):
        c = self.true(model(6, {"ball": {"jagah": [0, 25], "chaal": [0, 20]}}, vazan("ball"), [farsh("ball")]))
        self.assertAlmostEqual(ask(c, kab="ruka", kiska="ball"), 2.0, places=9)                 # u/g, found and not waited for
        self.assertEqual([round(ask(c, kya="jagah", kiska="ball", t=2, disha="y", se=k), 9) for k in ("zameen", 25)], [45, 20])      # the same ball from the ground and from the hand
        self.assertAlmostEqual(ask(c, kya="tvaran", kiska="ball", t=2, disha="y"), -G)          # at rest for a moment, and still pulled
        self.assertAlmostEqual(ask(c, kab="laga", kiska="ball"), 2 + sqrt(2 * 45 / G), places=9)
        self.assertAlmostEqual(ask(c, kya="rasta", kiska="ball", t=4), 40, places=6)            # the way gone, not the displacement

    def test_a_bounce_and_what_is_left_of_it(self):
        c = self.true(model(3, {"ball": {"jagah": [0, 5]}}, vazan("ball"), [farsh("ball", uchhal=0.6)]))
        hit = bal.nikalo(c, {"kab": "laga", "kiska": "ball"})["ghatna"]
        self.assertAlmostEqual(hit["tezi"], sqrt(2 * G * 5), places=9)
        self.assertAlmostEqual(ask(c, kya="jagah", kiska="ball", t=1 + 0.6, disha="y"), 0.36 * 5, places=6)      # e² of the height
        self.assertEqual({g["kya"] for g in bal.agar(c.model, ["farsh_ball"])["chaal"].ghatna} & {"laga", "uchhla"}, set())      # no floor, no bounce: run, not written

    def test_a_box_on_a_slope_holds_till_its_angle_and_then_slides(self):
        def slope(deg, us, uk):
            a = radians(deg)
            return model(1, {"box": {}}, vazan("box"), [farsh("box", n=[-sin(a), cos(a)], pakad=us, ghisav=uk)])
        self.assertAlmostEqual(ask(self.true(slope(20, 0.5, 0.4)), kya="tezi", kiska="box", t=1), 0)
        c = self.true(slope(30, 0.5, 0.4))
        self.assertAlmostEqual(ask(c, kya="tezi", kiska="box", t=1), G * (sin(pi / 6) - 0.4 * cos(pi / 6)), places=9)
        held = self.true(slope(20, 0.5, 0.4))
        self.assertAlmostEqual(hypot(*ask(held, kya="bal", kaunsa="ragad", kiska="box", t=0.5)), G * sin(radians(20)), places=9)      # it holds with what is needed, not with its limit

    def test_a_disc_rolls_or_slides_by_the_floors_hold(self):
        a = radians(30)
        def down(us, phail):
            return model(1, {"disc": {"r": 0.5, "phail": phail, "jagah": [-0.5 * sin(a), 0.5 * cos(a)]}}, vazan("disc"), [farsh("disc", n=[-sin(a), cos(a)], pakad=us, ghisav=us)])
        for phail in (1.0, 0.5, 0.4):
            self.assertAlmostEqual(ask(self.true(down(0.9, phail)), kya="tezi", kiska="disc", t=1), G * sin(a) / (1 + phail), places=8)
        slid = self.true(down(0.05, 0.5))
        self.assertAlmostEqual(ask(slid, kya="tezi", kiska="disc", t=1), G * (sin(a) - 0.05 * cos(a)), places=8)
        spun = self.true(model(3, {"disc": {"r": 0.5, "phail": 0.5, "jagah": [0, 0.5], "chaal": [6, 0]}}, vazan("disc"), [farsh("disc", pakad=0.4, ghisav=0.3)]))
        self.assertAlmostEqual(ask(spun, kab="pakda", kiska="disc"), 6 / (3 * 0.3 * G), places=8)      # it slides, and from here it rolls
        self.assertAlmostEqual(ask(spun, kya="chaal", kiska="disc", t=3, disha="x"), 4, places=8)
        self.assertAlmostEqual(ask(spun, kya="ghoom", kiska="disc", t=3), -8, places=8)

    def test_two_things_over_a_pulley_and_one_on_a_table(self):
        c = self.true(model(1, {"a": {"mass": 3, "jagah": [-1, 0]}, "b": {"mass": 5, "jagah": [1, 0]}}, vazan("a", "b"),
                            [{"id": "dor", "kism": "rassi", "kisne": "a", "kispar": "b", "charkhi": [[-1, 4], [1, 4]]}]))
        self.assertAlmostEqual(ask(c, kya="tvaran", kiska="b", t=0.5, disha="y"), -(5 - 3) * G / 8, places=9)
        self.assertAlmostEqual(ask(c, kya="bal", kaunsa="dor", kiska="a", t=0.5, disha="y"), 2 * 3 * 5 * G / 8, places=9)
        c = self.true(model(1, {"trolley": {"mass": 20, "jagah": [-3, 0]}, "latka": {"mass": 3, "jagah": [0, -1]}}, vazan("trolley", "latka"),
                            [farsh("trolley", pakad=0.04, ghisav=0.04), {"id": "dor", "kism": "rassi", "kisne": "trolley", "kispar": "latka", "charkhi": [[0, 0], [0, 0]]}]))
        a = (3 * G - 0.04 * 20 * G) / 23
        self.assertAlmostEqual(ask(c, kya="chaal", kiska="trolley", t=1, disha="x"), a, places=8)
        self.assertAlmostEqual(ask(c, kya="bal", kaunsa="dor", kiska="latka", t=0.5, disha="y"), 3 * (G - a), places=8)

    def test_boxes_pushed_in_a_row_and_a_box_on_a_moving_floor(self):
        push = {"id": "haath", "kism": "dhakka", "kisne": "aadmi", "kispar": "a", "f": [12, 0]}
        c = self.true(model(1, {"aadmi": {"thos": True}, "a": {"mass": 1, "jagah": [0, 0]}, "b": {"mass": 2, "jagah": [1, 0]}, "c": {"mass": 3, "jagah": [2, 0]}}, [push],
                            [{"id": "ab", "kism": "takkar", "kisne": "a", "kispar": "b", "n": [1, 0], "motai": 1}, {"id": "bc", "kism": "takkar", "kisne": "b", "kispar": "c", "n": [1, 0], "motai": 1}]))
        self.assertEqual([round(ask(c, kya="bal", kaunsa=k, kiska=i, t=0.5, disha="x"), 9) for k, i in (("ab", "b"), ("ab", "a"), ("bc", "c"))], [10, -10, 6])
        def train(f):                                   # a box of 1 kg on a floor of 4 kg that is pulled
            return model(1, {"engine": {"thos": True}, "farsh": {"mass": 4}, "box": {"mass": 1, "jagah": [0, 0.5]}}, vazan("farsh", "box") + [{"id": "kheench", "kism": "dhakka", "kisne": "engine", "kispar": "farsh", "f": [f, 0]}],
                         [farsh("farsh"), {"id": "pair", "kism": "takkar", "kisne": "farsh", "kispar": "box", "n": [0, 1], "motai": 0.5, "pakad": 0.3, "ghisav": 0.2}])
        c = self.true(train(10))
        self.assertEqual([round(ask(c, kya="chaal", kiska=i, t=1, disha="x"), 9) for i in ("farsh", "box")], [2, 2])      # friction carries it forward
        c = self.true(train(30))
        self.assertEqual([round(ask(c, kya="chaal", kiska=i, t=1, disha="x"), 9) for i in ("farsh", "box")], [7, 2])      # too fast: it slips back, and friction still pushes it on

    def test_a_circle_in_the_air_and_the_cord_that_goes_slack(self):
        L = 2.0
        def whirl(u, T):
            return model(T, {"bob": {"jagah": [0, -L], "chaal": [u, 0]}}, vazan("bob"), [{"id": "dor", "kism": "rassi", "kisne": "zameen", "kispar": "bob", "lambai": L}])
        u = sqrt(5 * G * L) * 1.0001
        c = self.true(whirl(u, 1.2))
        self.assertAlmostEqual(ask(c, kya="bal", kaunsa="dor", kiska="bob", t=0, disha="y"), G + u * u / L, places=9)
        self.assertNotIn("dheeli", {g["kya"] for g in c.ghatna})
        u = sqrt(4 * G * L)                             # not enough: it leaves the circle where the cord has nothing left to pull
        c = self.true(whirl(u, 1.0))
        t = ask(c, kab="dheeli", kiska="bob")
        self.assertAlmostEqual(ask(c, kya="jagah", kiska="bob", t=t, disha="y"), L * (u * u - 2 * G * L) / (3 * G * L), places=5)
        c = self.true(model(2 * pi * sqrt(L / G) / 4, {"bob": {"jagah": [0.01, -sqrt(L * L - 1e-4)]}}, vazan("bob"), [{"id": "danda", "kism": "danda", "kisne": "zameen", "kispar": "bob"}]))
        self.assertAlmostEqual(ask(c, kya="jagah", kiska="bob", t=c.model["T"], disha="x"), 0, places=5)      # a quarter of a small swing

    def test_a_cord_that_is_cut_lets_it_go_straight_on(self):
        stone = {"jagah": [2, 0], "chaal": [0, 3]}
        c = self.true(model(2, {"patthar": stone}, (), [{"id": "dor", "kism": "rassi", "kisne": "zameen", "kispar": "patthar", "tak": 1.0}]))
        at, v = ask(c, kya="jagah", kiska="patthar", t=1), ask(c, kya="chaal", kiska="patthar", t=1)
        self.assertAlmostEqual(at[0], 2 * cos(1.5), places=6)
        self.assertAlmostEqual(at[0] * v[0] + at[1] * v[1], 0, places=6)      # it leaves along the tangent
        self.assertEqual([round(x, 6) for x in ask(c, kya="jagah", kiska="patthar", t=2)], [round(a + b, 6) for a, b in zip(at, v)])
        self.assertEqual(ask(c, kab="kati"), 1.0)

    def test_a_ladder_on_a_smooth_wall_stands_or_slips(self):
        L, a = 3.0, acos(1 / 3)                         # its foot 1 m from the wall
        def ladder(us):
            half = [L / 2 * cos(a), L / 2 * sin(a)]
            return model(0.1, {"seedhi": {"mass": 20, "r": L / 2, "phail": 1 / 3, "jagah": half}, "deewar": {"thos": True, "jagah": [L * cos(a), 0]}}, vazan("seedhi"),
                         [farsh("seedhi", kahan=[-half[0], -half[1]], pakad=us, ghisav=us / 2), {"id": "deewar_par", "kism": "satah", "kisne": "deewar", "kispar": "seedhi", "n": [-1, 0], "kahan": half}])
        c = self.true(ladder(0.4))
        wall = 20 * G * cos(a) / (2 * sin(a))           # moments about the foot
        self.assertAlmostEqual(ask(c, kya="bal", kaunsa="deewar_par", kiska="seedhi", t=0.05, disha="x"), -wall, places=6)
        self.assertAlmostEqual(ask(c, kya="bal", kaunsa="farsh_seedhi.ragad", kiska="seedhi", t=0.05, disha="x"), wall, places=6)
        self.assertGreater(ask(self.true(ladder(0.1)), kya="tezi", kiska="seedhi", t=0.1), 0.01)      # a smoother floor: it slips
        both = ladder(0.4)
        both["lagaav"][1].update(pakad=0.3, ghisav=0.2)
        self.assertIn("cannot be found", " ".join(bal.jaanch(both)))

    def test_a_cord_wound_on_a_wheel_and_a_wheel_coming_down_its_cord(self):
        R = 0.2
        c = self.true(model(1, {"pahiya": {"mass": 20, "r": R, "phail": 0.5}, "bhaar": {"mass": 2.5, "jagah": [R, -1]}}, vazan("pahiya", "bhaar"),
                            [{"id": "dhuri", "kism": "dhuri", "kisne": "zameen", "kispar": "pahiya", "par": [0, 0]}, {"id": "dor", "kism": "rassi", "kisne": "pahiya", "kispar": "bhaar", "lipti": {"par": "pahiya", "kahan": [R, 0]}}]))
        a = 2.5 * G / (2.5 + 20 / 2)
        self.assertAlmostEqual(ask(c, kya="chaal", kiska="bhaar", t=1, disha="y"), -a, places=8)
        self.assertAlmostEqual(ask(c, kya="ghoom", kiska="pahiya", t=1), -a / R, places=8)
        self.assertAlmostEqual(ask(c, kya="gati_urja", kiska=["bhaar", "pahiya"], t=1), 2.5 * G * a / 2, places=6)
        c = self.true(model(1, {"chakri": {"mass": 1, "r": R, "phail": 0.5, "jagah": [R, -1]}}, vazan("chakri"), [{"id": "dor", "kism": "rassi", "kisne": "zameen", "kispar": "chakri", "lipti": {"par": "chakri", "kahan": [-R, 0]}}]))
        self.assertAlmostEqual(ask(c, kya="tvaran", kiska="chakri", t=0.5, disha="y"), -2 * G / 3, places=8)

    def test_a_bumper_only_pushes_and_likes_push_away(self):
        c = self.true(model(2, {"gaadi": {"mass": 2, "chaal": [3, 0]}, "deewar": {"thos": True, "jagah": [4, 0]}}, [{"id": "spring", "kism": "spring", "kisne": "deewar", "kispar": "gaadi", "k": 200, "lambai": 1, "sirf_dabe": True}]))
        self.assertAlmostEqual(ask(c, kya="chaal", kiska="gaadi", t=0.9, disha="x"), 3, places=9)      # it has not come to it yet
        t = ask(c, kab="ruka", kiska="gaadi")
        self.assertAlmostEqual(ask(c, kya="jagah", kiska="gaadi", t=t, disha="x"), 3 + 3 * sqrt(2 / 200), places=4)
        self.assertAlmostEqual(ask(c, kya="chaal", kiska="gaadi", t=2, disha="x"), -3, places=4)
        c = self.true(model(6, {"alpha": {"jagah": [-10, 0], "chaal": [4, 0]}, "naabhik": {"thos": True, "jagah": [0, 0]}}, [{"id": "door_bhagana", "kism": "gravitation", "kisne": "naabhik", "kispar": "alpha", "mu": -4}]))
        t = ask(c, kab="ruka", kiska="alpha")
        self.assertAlmostEqual(ask(c, kya="doori", kiska="alpha", t=t, se="naabhik"), 4 / (8 + 0.4), places=4)      # how near it comes, by its energy

    def test_a_door_turns_on_its_hinge(self):
        d, F = 0.4, 6.0
        c = self.true(model(0.2, {"darwaza": {"mass": 3, "r": 0.4, "phail": 1 / 3}, "haath": {"thos": True}}, [{"id": "dhakka", "kism": "dhakka", "kisne": "haath", "kispar": "darwaza", "f": [0, F], "kahan": [d, 0]}],
                            [{"id": "kabza", "kism": "dhuri", "kisne": "zameen", "kispar": "darwaza", "par": [-d, 0]}]))
        start = c.pal[0]["a"]["darwaza"]
        self.assertAlmostEqual(start[2], F * 2 * d / (3 * 0.4 ** 2 / 3 + 3 * d * d), places=9)      # torque about the hinge over I about the hinge
        self.assertAlmostEqual(ask(c, kya="doori", kiska="darwaza", t=0.2, se="zameen"), ask(c, kya="doori", kiska="darwaza", t=0.2), places=9)
        x, y = ask(c, kya="jagah", kiska="darwaza", t=0.2)
        self.assertAlmostEqual(hypot(x + d, y), d, places=9)                                        # it stays on its hinge

    def test_hits_share_momentum_and_a_row_of_balls_passes_it_on(self):
        balls = {k: {"r": 0.5, "jagah": [2 * i if k == "a" else i, 0], "chaal": [0, 0]} for i, k in enumerate("abcd", 0)}
        balls["a"].update(jagah=[-2, 0], chaal=[3, 0])
        touch = [{"id": x + y, "kism": "takkar", "kisne": x, "kispar": y, "uchhal": 1} for x, y in ("ab", "bc", "cd")]
        c = self.true(model(2, balls, (), touch))
        self.assertEqual([round(ask(c, kya="chaal", kiska=k, t=2, disha="x"), 9) for k in "abcd"], [0, 0, 0, 3])
        for e in (0.0, 0.5, 1.0):
            c = self.true(model(2, {"truck": {"mass": 9, "r": 1, "jagah": [0, 0], "chaal": [4, 0]}, "car": {"mass": 1, "r": 1, "jagah": [4, 0]}}, (), [{"id": "t", "kism": "takkar", "kisne": "truck", "kispar": "car", "uchhal": e}]))
            self.assertAlmostEqual(ask(c, kya="momentum", kiska=["truck", "car"], t=2, disha="x"), 36, places=9)
            self.assertAlmostEqual(ask(c, kya="chaal", kiska="car", t=2, disha="x"), 9 * 4 * (1 + e) / 10, places=9)
            hit = bal.nikalo(c, {"kab": "laga"})["ghatna"]["jhatka"]
            self.assertAlmostEqual(hit["truck"][0], -hit["car"][0], places=9)      # the small car is hit no harder than the truck

    def test_a_firework_breaks_and_its_middle_goes_on(self):
        whole = {"mass": 3, "jagah": [0, 0], "chaal": [8, 20], "toot": {"pal": 1.5, "naam": ["p", "q"], "hissa": 1 / 3, "urja": 40, "disha": [1, 1]}}
        c = self.true(model(3, {"goli": whole}, vazan("goli")))
        for axis, want in (("x", 24), ("y", 60 - G * 4.5)):
            p, q = (ask(c, kya="jagah", kiska=k, t=3, disha=axis) for k in "pq")
            self.assertAlmostEqual(p / 3 + 2 * q / 3, want, places=8)
        self.assertAlmostEqual(ask(c, kya="gati_urja", kiska=["p", "q"], t=1.5) - 0.5 * 3 * (64 + 25), 40, places=8)
        with self.assertRaises(bal.Galat):
            ask(c, kya="jagah", kiska="goli", t=2)      # there is no whole one now

    def test_a_spring_keeps_its_energy_and_the_air_takes_it(self):
        spring = {"id": "s", "kism": "spring", "kisne": "zameen", "kispar": "m", "k": 9, "lambai": 2}
        c = self.true(model(2, {"m": {"jagah": [3, 0]}}, [spring]))
        self.assertAlmostEqual(ask(c, kya="jagah", kiska="m", t=2, disha="x"), 2 + cos(6), places=7)
        self.assertAlmostEqual(ask(c, kya="gati_urja", kiska="m", t=1.3) + ask(c, kya="sthiti_urja", kiska="m", t=1.3), 4.5, places=6)
        air = {"id": "hawa", "kism": "hawa", "kisne": "zameen", "kispar": "boond", "c": 0.1}
        c = self.true(model(6, {"boond": {"jagah": [0, 200]}}, vazan("boond") + [air]))
        self.assertAlmostEqual(ask(c, kya="tezi", kiska="boond", t=6), sqrt(G / 0.1), places=3)      # its last, steady speed
        self.assertAlmostEqual(ask(c, kya="kaam", kiska="boond", kaunsa="", t=6), ask(c, kya="gati_urja", kiska="boond", t=6), places=6)      # all the work is its kinetic energy

    def test_a_chosen_number_is_not_written_unless_it_cancels(self):
        a = radians(30)
        m = model(1, {"box": {"mass": 7}}, vazan("box"), [farsh("box", n=[-sin(a), cos(a)], pakad=0.2, ghisav=0.1)], chuna=["cheezein.box.mass"])
        self.assertTrue(bal.likh_sakte(m, {"kya": "tezi", "kiska": "box", "t": 1}))                   # any mass slides so
        self.assertFalse(bal.likh_sakte(m, {"kya": "bal", "kaunsa": "normal", "kiska": "box", "t": 1, "disha": "y"}))

    def test_every_missing_or_wrong_field_is_said_in_a_sentence(self):
        good = model(1, {"box": {"r": 0.5, "phail": 0.5, "jagah": [0, 0.5]}, "bob": {"jagah": [3, 1]}}, vazan("box", "bob") + [{"id": "d", "kism": "dhakka", "kisne": "zameen", "kispar": "box", "f": [1, 0], "kahan": [0, 0.5], "tak": 0.5}],
                     [farsh("box", pakad=0.5, ghisav=0.4), farsh("bob"), {"id": "r", "kism": "rassi", "kisne": "zameen", "kispar": "bob", "lambai": 9}])
        self.assertEqual(bal.jaanch(good), [])
        said = 0
        def walk(at, path):
            for k in list(at) if isinstance(at, dict) else range(len(at)):
                yield path + [k]
                if isinstance(at[k], (dict, list)):
                    yield from walk(at[k], path + [k])
        for path in walk(good, []):
            for how in ("gaya", "text", "none", "list"):
                m = copy.deepcopy(good)
                at = m
                for k in path[:-1]:
                    at = at[k]
                if how == "gaya":
                    del at[path[-1]]
                else:
                    at[path[-1]] = {"text": "kuchh", "none": None, "list": [[]]}[how]
                got = bal.jaanch(m)                      # it may still be a true model (a friction less), but it never falls over
                self.assertTrue(all(isinstance(x, str) and x for x in got))
                said += bool(got)
        self.assertGreater(said, 200)
        for broken, word in (({"kisne": ""}, "a force is always somebody's"), ({"kisne": "bhoot"}, "'bhoot' is not one of the things"), ({"kispar": "zameen"}, "never moves"), ({"g": [0]}, "two numbers"), ({"kism": "jadu"}, "kism is one of")):
            m = copy.deepcopy(good)
            m["bal"][0].update(broken)
            self.assertIn(word, " ".join(bal.jaanch(m)))

    def test_a_run_that_was_spoiled_is_caught(self):
        a = radians(30)
        def fresh():
            return bal.chalao(model(1.5, {"box": {"chaal": [0, 0]}, "ball": {"jagah": [5, 2]}}, vazan("box", "ball"), [farsh("box", n=[-sin(a), cos(a)], pakad=0.2, ghisav=0.1), farsh("ball", uchhal=0.5)]))
        self.assertEqual(bal.sach(fresh()), [])
        def partner(p):
            p["bal"][:] = [f for f in p["bal"] if not (f["id"] == "w_ball" and f["kispar"] == "zameen")]
        def twice(p):
            p["bal"] += [dict(f, id="w_dobara", v=list(f["v"])) for f in p["bal"] if f["id"] == "w_box"]
        def helps(p):
            for f in p["bal"]:
                f["v"] = [-v for v in f["v"]] if f["id"].endswith(".ragad") else f["v"]
        def into(p):
            p["S"]["ball"][1] = -0.2
        def faster(p):
            p["S"]["ball"][4] *= 3
        two = model(1, {"box": {"r": 0.5, "phail": 0.5, "jagah": [0, 0.5]}}, vazan("box"), [dict(farsh("box"), id=k, kahan=[x, -0.5]) for k, x in (("a", -0.4), ("b", 0), ("c", 0.4))])
        self.assertIn("cannot be told apart", " ".join(bal.jaanch(two)))      # three feet on one floor: which carries how much?
        for spoil, word in ((partner, "no equal and opposite"), (twice, "do not add up"), (helps, "helps the sliding"), (into, "inside"), (faster, "energy has risen")):
            c = fresh()
            spoil(c.pal[len(c.pal) // 2])
            self.assertIn(word, " ".join(bal.sach(c)), spoil.__name__)

    def test_the_writer_is_told_what_he_may_ask(self):
        m = model(1, {"ball": {"jagah": [0, 1]}}, vazan("ball"), [farsh("ball")])
        said = bal.puchne_ke_tareeke(m)
        self.assertIn("laga (ball)", said)
        self.assertIn("w_ball, farsh_ball", said)
        with self.assertRaises(bal.Galat) as no:
            ask(m, kab="uchhla", kiska="ball")
        self.assertIn("happened 0 times", str(no.exception))


if __name__ == "__main__":
    unittest.main()
