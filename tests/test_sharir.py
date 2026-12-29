"""A body that pushes itself along (bie/brain/saancha/sharir.py), held against what is known from outside the engine."""
import unittest
from copy import deepcopy
from functools import lru_cache
from json import dumps, loads
from math import radians, tan

from bie.brain.saancha import sharir as s

G = 9.8
CHAAL = {"kya": "chalna", "kadam": 3, "lambai": 0.5, "samay": 0.9}


def model(*kaam, pakad=0.7, **more):
    return {"schema": s.SCHEMA, "sharir": {"oonchai": 1.5, "vazan": 42}, "zameen": {"pakad": pakad}, "kaam": list(kaam), "kahan_se": "his middle's first place", **more}


@lru_cache(maxsize=None)
def _run(text):
    return s.chalao(loads(text))


def run(m):
    return _run(dumps(m, sort_keys=True))


def read(r, kya, **more):
    return s.nikalo(r, {"kya": kya, **more})["value"]


class TheBody(unittest.TestCase):
    def test_his_parts_make_the_whole_of_him(self):
        parts = s.ang(model(CHAAL))
        self.assertAlmostEqual(sum(a["mass"] for a in parts), 42, delta=0.1)
        self.assertEqual(len(parts), 14)
        self.assertEqual(parts[0]["kism"], "dhad")
        seen = set()
        for a in parts:                                              # every part after the one it hangs on
            self.assertTrue(not a["kis"] or a["kis"] in seen, a["id"])
            seen.add(a["id"])


class OnTheGround(unittest.TestCase):
    def test_a_road_lets_him_walk_and_ice_without_friction_leaves_him_where_he_is(self):
        road, ice = run(model(CHAAL)), run(model(CHAAL, pakad=0.0))
        self.assertAlmostEqual(read(road, "aage"), 1.0, delta=0.02)        # half a step, two whole steps, and the last foot brought beside
        self.assertIsNone(road.gira)
        self.assertLess(abs(read(ice, "aage")), 0.005)
        self.assertLess(max(abs(p["x"] - ice.pal[0]["x"]) for p in ice.pal), 0.005)
        for r in (road, ice):
            self.assertEqual(s.sach(r), [])

    def test_the_friction_he_needs_is_what_walkers_are_known_to_need(self):
        need = read(run(model(CHAAL)), "pakad")                      # Redfern et al. 2001: about 0.17 to 0.25 at an easy pace
        self.assertGreater(need, 0.12)
        self.assertLess(need, 0.3)
        slow, quick = (read(run(model({**CHAAL, "samay": t})), "pakad") for t in (1.2, 0.75))
        self.assertLess(slow, need)
        self.assertGreater(quick, need)

    def test_on_little_friction_he_gets_no_more_than_that_friction_can_give(self):
        r = run(model(CHAAL, pakad=0.02))
        self.assertGreater(read(r, "aage"), 0.1)                     # ice that is only nearly smooth still takes him along
        self.assertLessEqual(max(p["vx"] for p in r.pal), 0.02 * G * r.T + 1e-6)

    def test_the_ground_bears_his_weight_no_more_and_no_less(self):
        r = run(model({"kya": "khada", "der": 1.0}))
        for t in (0.2, 0.9):
            self.assertAlmostEqual(read(r, "bojh", t=t), 42 * G, delta=2)
            self.assertAlmostEqual(read(r, "dhakka", t=t), 0, delta=1)

    def test_he_stands_on_a_slope_while_his_friction_is_more_than_its_tan(self):
        for dhal in (10, 20):
            edge = tan(radians(dhal))
            held = run(model({"kya": "khada", "der": 1.0}, zameen={"pakad": round(edge + 0.06, 3), "dhal": dhal}))
            gone = run(model({"kya": "khada", "der": 1.0}, zameen={"pakad": round(edge - 0.06, 3), "dhal": dhal}))
            self.assertLess(abs(read(held, "aage")), 0.005)
            self.assertLess(gone.pal[-1]["x"] - gone.pal[0]["x"], -0.03)

    def test_a_foot_put_ahead_stops_him_and_one_put_beneath_lets_him_fall(self):
        stops, falls, ice = (run(model({"kya": "rukna", "chaal": 1.4, **a}, pakad=p)) for a, p in (({}, 0.7), ({"aage": 0.03}, 0.7), ({}, 0.0)))
        self.assertIsNone(stops.gira)
        self.assertAlmostEqual(read(stops, "chaal"), 0, delta=0.02)
        self.assertIsNotNone(falls.gira)
        self.assertAlmostEqual(read(ice, "chaal"), ice.pal[0]["vx"], delta=1e-6)          # nothing takes his speed away, not even his fall

    def test_who_falls_comes_to_lie_on_the_ground_and_it_bears_him_there(self):
        for m in (model({"kya": "rukna", "chaal": 1.4, "aage": 0.03}), model({"kya": "rukna", "chaal": 1.4}, pakad=0.0)):
            r = run(m)
            last = r.pal[-1]
            self.assertGreater(abs(last["jhuk"]), 55)
            self.assertAlmostEqual(last["vy"], 0, delta=0.02)
            self.assertAlmostEqual(sum(v["F"][1] for v in last["chhua"].values()), 42 * G, delta=6)
            self.assertGreater(sum(v["F"][1] for k, v in last["chhua"].items() if k.startswith("hatheli")), 100)      # his hands went out
            self.assertGreater(min(y for p in r.pal for _, y in p["jod"]), 0)          # nothing of him goes into the ground
            self.assertLess(max(p["y"] for p in r.pal[-60:]) - last["y"], 0.06)        # and it does not throw him up again
            self.assertEqual(s.sach(r), [])


class InTheAir(unittest.TestCase):
    def test_a_jump_is_as_high_as_the_speed_he_leaves_with(self):
        for pakad in (0.7, 0.0):
            r = run(model({"kya": "kood", "neeche": 0.42, "samay": 0.26}, pakad=pakad))
            top = max(range(len(r.pal)), key=lambda i: r.pal[i]["y"])
            off = 1 + max(i for i in range(top) if sum(v["F"][1] for v in r.pal[i]["chhua"].values()) > 1)      # the ground's last push
            v, y = r.pal[off]["vy"], r.pal[off]["y"]
            self.assertAlmostEqual(max(p["y"] for p in r.pal) - y, v * v / 2 / G, delta=v * s.H / 2 + 5e-4)
            self.assertGreater(read(r, "uthaan"), 0.12)
            self.assertLess(abs(read(r, "aage")), 0.03)
            self.assertEqual(s.sach(r), [])

    def test_one_who_pulls_himself_in_turns_faster_and_his_middle_does_not_care(self):
        r = run({**model({"kya": "sikudna", "samay": 0.4}, {"kya": "khada", "der": 0.3}), "shuru": {"upar": 8, "chaal": [1.0, 3.0], "ghoom": 0.6}})
        early, late = ((r.par(t + 0.05)["jhuk"] - r.par(t)["jhuk"]) / 0.05 for t in (0.0, 0.6))
        self.assertGreater(abs(late), 1.25 * abs(early))
        p = r.par(0.6)
        self.assertAlmostEqual(p["x"] - r.pal[0]["x"], 1.0 * 0.6, delta=0.01)
        self.assertAlmostEqual(p["y"] - r.pal[0]["y"], 3.0 * 0.6 - G * 0.36 / 2, delta=0.02)


class WithAThing(unittest.TestCase):
    TRUNK = {"mass": 18, "pakad": 0.4, "ghisav": 0.35}

    def push(self, pakad=0.7, **thing):
        return run(model({"kya": "dhakelna", "kadam": 3, "lambai": 0.32, "samay": 1.0}, pakad=pakad, cheez={**self.TRUNK, **thing}))

    def test_what_his_hands_give_comes_from_under_his_feet(self):
        r = self.push()
        self.assertGreater(read(r, "cheez"), 0.6)
        self.assertIsNone(r.gira)
        p = r.par(1.6)
        ground, M = sum(v["F"][0] for v in p["chhua"].values()), r.mass
        q = r.par(1.6 + s.H)
        self.assertAlmostEqual(ground - p["cheez"]["F"], M * (q["vx"] - p["vx"]) / s.H, delta=0.05 * M * G)
        lost = self.push(pakad=0.02)
        self.assertLess(read(lost, "cheez"), 0.01)
        self.assertIsNotNone(lost.gira)

    def test_his_work_goes_into_heat_under_the_thing(self):
        r = self.push()
        e = r.pal[-1]["urja"]
        self.assertAlmostEqual(e["cheez_garmi"], 0.35 * 18 * G * read(r, "cheez"), delta=1)
        self.assertAlmostEqual(e["muscle"], e["cheez_garmi"] + e["garmi"] + e["chaal"] + e["unchai"] + e["cheez"], delta=3)


class WhatCannotBe(unittest.TestCase):
    def test_every_wrong_thing_is_said_in_a_sentence(self):
        for spoil, word in ((lambda m: m.pop("schema"), "schema"), (lambda m: m["sharir"].pop("vazan"), "vazan"), (lambda m: m["zameen"].update(pakad=-1), "pakad"), (lambda m: m["zameen"].update(ghisav=0.9), "not held better"),
                            (lambda m: m.update(kaam=[]), "at least one"), (lambda m: m["kaam"][0].update(kya="udna"), "udna"), (lambda m: m["kaam"][0].pop("kadam"), "kadam missing"), (lambda m: m["kaam"][0].update(lambai=3), "lambai"),
                            (lambda m: m["kaam"][0].update(tezi=1), "no such field"), (lambda m: m["zameen"].update(dhal=8), "slope"), (lambda m: m["kaam"].append({"kya": "kood"}), "walk"), (lambda m: m["kaam"].insert(0, {"kya": "kood"}), "last thing"),
                            (lambda m: m["kaam"].append({"kya": "rukna", "chaal": 1}), "first thing"), (lambda m: m["kaam"].append({"kya": "sikudna"}), "air"), (lambda m: m.update(shuru={"upar": 3}), "not on the ground"),
                            (lambda m: m.update(cheez={"mass": 10, "pakad": 0.3}), "nobody pushes"), (lambda m: m.update(kaam=[{"kya": "dhakelna", "kadam": 2}]), "what his hands push"), (lambda m: m.update(hawa=1), "no such field")):
            bad = deepcopy(model(CHAAL))
            spoil(bad)
            found = s.jaanch(bad)
            self.assertTrue(any(word in x for x in found), (word, found))

    def test_what_nobody_is_strong_enough_for_is_refused(self):
        found = s.jaanch(model({"kya": "kood", "neeche": 0.45, "samay": 0.2}))
        self.assertTrue(any("N m" in x for x in found), found)
        self.assertEqual(s.jaanch(model(CHAAL)), [])

    def test_a_run_that_was_tampered_with_does_not_hold(self):
        for spoil, word in ((lambda p: p["chhua"]["pair.paas.edi"].update(F=[900.0, 1.0]), "friction"), (lambda p: p["chhua"]["pair.paas.edi"].update(F=[0.0, -20.0]), "pulls"), (lambda p: p.update(vx=p["vx"] + 1.0), "gets")):
            r = s.chalao(model({"kya": "khada", "der": 1.0}))
            for p in r.pal[60:]:
                spoil(p)
            self.assertTrue(any(word in x for x in s.sach(r)), (word, s.sach(r)))

    def test_what_is_not_in_the_run_is_not_told(self):
        r = run(model(CHAAL))
        for puch in ({"kya": "rang"}, {"kya": "cheez"}, {"kya": "aage", "t": 99}):
            with self.assertRaises(s.Galat):
                s.nikalo(r, puch)


if __name__ == "__main__":
    unittest.main()
