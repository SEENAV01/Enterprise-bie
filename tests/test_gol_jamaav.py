"""A cycle's bodies stand in a ring (bie/brain/gol_jamaav.py). A dairy's jars of our own; no line of any book."""
import importlib.util
import math
import sys
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import dhaara_drishya as dd  # noqa: E402
from bie.brain import dhaara_parchi as dp  # noqa: E402
from bie.brain import ghatna_khel as gk  # noqa: E402
from bie.brain import gol_jamaav as gj  # noqa: E402
from tests.test_kyun_paar import parchi  # noqa: E402

# jars that are filled, sold and washed; the tap serves two of the three, the floor carries all, the truck brings milk to one, the shutter leads out from the full ones
JAR = parchi("Jar ka chakkar", {"khaali": {}, "bhara": {}, "ganda": {}, "doodh": {}, "paani": {}, "dhool": {"ling": "f"}},
             {"almaari": {"naam": "Almaari", "ling": "f", "hai": {"khaali": 6}}, "mez": {"naam": "Mez", "ling": "f", "hai": {"bhara": 5}}, "tokri": {"naam": "Tokri", "ling": "f", "hai": {"ganda": 5}}, "truck": {"naam": "Truck", "hai": {"doodh": 9}},
              "nal": {"naam": "Nal", "hai": {"paani": 20}}, "farsh": {"naam": "Farsh", "hai": {"dhool": 9}}, "sadak": {"naam": "Sadak", "ling": "f", "hai": {"bhara": 0, "khaali": 0}}},
             [{"naam": "Bharne wala", "leta": {"khaali@almaari": 1, "doodh@truck": 1, "dhool@farsh": 1}, "deta": {"bhara@mez": 1}}, {"naam": "Pilane wala", "leta": {"bhara@mez": 1, "paani@nal": 1, "dhool@farsh": 1}, "deta": {"ganda@tokri": 1}},
              {"naam": "Dhone wala", "leta": {"ganda@tokri": 1, "paani@nal": 1, "dhool@farsh": 1}, "deta": {"khaali@almaari": 1}}, {"naam": "Shutter", "leta": {"bhara@mez": 1}, "deta": {"bhara@sadak": 1}}])
JAR["sach"] = [{"kya": "bhara@sadak", "hota": "badhta", "srot": "ours"}]
JAR["drishya"] = "a small dairy, seen from the front, left to right: the shelf, the filler, the table"


class ARing(unittest.TestCase):
    def setUp(self):
        self.d = gj.jamaav(JAR)

    def test_the_round_stands_in_a_ring_and_what_feeds_it_in_the_middle(self):
        self.assertEqual([n for n, _, _ in self.d["ghera"]], ["almaari", "Bharne wala", "mez", "Pilane wala", "tokri", "Dhone wala"])
        self.assertEqual((self.d["beech"], self.d["beech_ko"], self.d["zameen"]), ("nal", ["Pilane wala", "Dhone wala"], "farsh"))
        self.assertEqual(sorted([n for n, _, _ in way] for way in self.d["bahar"]), [["Bharne wala", "truck"], ["mez", "Shutter", "sadak"]])

    def test_each_lies_by_the_next_and_all_within_the_picture(self):
        for (_, a, b), (_, c, d) in zip(self.d["ghera"], self.d["ghera"][1:] + self.d["ghera"][:1]):
            self.assertLess((a - c) ** 2 + ((b - d) * .5625) ** 2, 27 ** 2)
        for _, x, y in [*self.d["ghera"], *(q for way in self.d["bahar"] for q in way)]:
            self.assertTrue(6 <= x <= 94 and 6 <= y <= 94)
        turn = [(a - 50) * (d - 52) - (c - 50) * (b - 52) for (_, a, b), (_, c, d) in zip(self.d["ghera"], self.d["ghera"][1:])]
        self.assertTrue(all(v > 0 for v in turn))                    # clockwise, as the round goes

    def test_the_sides_that_the_form_gives_come_first(self):
        """The script says "upar ka dabba", and the ring stood another way round (11.7.2 d, 31 December 2026)."""
        kahi = gj.disha(JAR, [{"cheezon_ki_jagah": "Dukaan mein gol chakkar: upar mez, daayein pilane wala, neeche tokri; neeche se doodh aane ka raasta, upar sadak."}, {"cheezon_ki_jagah": "upar tokri, baayein bharne wala"}])
        self.assertEqual(kahi, {"mez": "upar", "Pilane wala": "daayein", "tokri": "neeche", "truck": "neeche", "sadak": "upar", "Bharne wala": "baayein"})      # its own place's words come before the board's; milk comes from where it lies
        d = gj.jamaav({**JAR, "disha": kahi})
        at = {n: (x, y) for n, x, y in [*d["ghera"], *(q for way in d["bahar"] for q in way)]}
        self.assertTrue(at["mez"][1] < 43 and at["tokri"][1] > 55 and at["Pilane wala"][0] > 57 and at["Bharne wala"][0] < 43, at)
        self.assertEqual([n for n, _, _ in d["ghera"]], [n for n, _, _ in self.d["ghera"]])      # the same round, clockwise as before
        self.assertTrue(all(6 <= v <= 94 for q in at.values() for v in q) and max(y for n, (_, y) in at.items() if n in [x[0] for x in d["ghera"]]) <= 80)
        self.assertEqual((dp.anjaan({**JAR, "disha": kahi}), gj.jamaav({**JAR, "disha": {}})), (dp.anjaan(JAR), self.d))

    def test_what_comes_in_is_on_the_left_and_what_goes_out_on_the_right(self):
        way = {w[0][0]: w[-1] for w in self.d["bahar"]}
        self.assertLess(way["Bharne wala"][1], way["mez"][1])

    def test_the_order_says_where_each_stands_and_no_longer_calls_it_a_row(self):
        said = dp.hukm(JAR)
        self.assertIn("ARRANGED AS ONE CLOSED RING", said)
        self.assertIn("IN THE MIDDLE of the ring: nal, large enough that its edge lies against Pilane wala and Dhone wala.", said)
        self.assertIn("for a lesson: a small dairy, seen from the front.", said)

    def test_what_is_no_such_cycle_keeps_its_scene(self):
        line = deepcopy(JAR)
        line["hisse"][2]["deta"] = {"khaali@sadak": 1}               # it does not come round
        seats = deepcopy(JAR)
        seats["jagah"]["mez"] |= {"chhota": True, "seat": {"bhara": 5}}      # electrons on the seats of a membrane
        two = deepcopy(JAR)
        two["jagah"]["kooda"] = {"naam": "Kooda", "kahan": "kooda", "hai": {"dhool": 1}}      # two things in the middle would not both touch what they feed
        for i in (0, 2):
            two["hisse"][i]["deta"]["dhool@kooda"] = 1
        for p in (line, seats, two):
            self.assertIsNone(gj.jamaav(p))
        self.assertIn("left to right", dp.hukm(line))


def _gol(r: float, a: float, b: float, n: int = 9) -> list:
    """A piece of a flat round, in percent: ``r`` of its full size, from angle a to b (from the top, clockwise)."""
    return [[round(50 + 50 * r * math.sin(math.radians(a + (b - a) * i / (n - 1))), 1), round(50 - 38 * r * math.cos(math.radians(a + (b - a) * i / (n - 1))), 1)] for i in range(n)]


def dairy() -> dict:
    """The jars' ring as the eyes would find it: it reaches from edge to edge, so the floor lies in two pieces, and the point on it was put on the upper one."""
    ring = ["almaari", "Bharne wala", "mez", "Pilane wala", "tokri", "Dhone wala"]
    bodies = {n: _gol(1.0, 60 * i - 30, 60 * i + 30) + _gol(0.62, 60 * i + 30, 60 * i - 30) for i, n in enumerate(ring)}
    bodies.update(nal=_gol(0.61, 0, 340, 18), truck=[[88, 20], [99, 20], [99, 31], [88, 31]], Shutter=[[84, 72], [90, 72], [90, 82], [84, 82]], sadak=[[90, 72], [99, 72], [99, 88], [90, 88]])
    floor = [[0, 0], [100, 0], [100, 49], *_gol(1.02, 88, -88, 25), [0, 49]]
    at = {n: [sum(x for x, _ in q) / len(q), sum(y for _, y in q) / len(q)] for n, q in bodies.items()}
    return {"picture": "dairy", "at": {**at, "nal": [50, 50], "farsh": [50, 5]}, "areas": {**{n: {"poly": q} for n, q in bodies.items()}, "farsh": {"poly": floor}}}


NEECHE = [[0, 51], *_gol(1.02, 268, 92, 25), [100, 51], [100, 100], [0, 100]]      # the lower floor


class TheGroundInPieces(unittest.TestCase):
    """Job bi7-g (31 December 2026): of the stroma round the Calvin cycle only the upper arc was found, and the enzyme at the ring's foot "does not touch" the fluid it lies in."""

    def test_a_body_at_the_foot_touches_the_ground_that_is_all_round_it(self):
        world = dairy()
        self.assertTrue(any("'Pilane wala' does not touch 'farsh'" in x for x in gk.tasveer_jaanch(JAR, world)))
        world["areas"]["farsh"]["aur"] = [NEECHE]
        self.assertEqual([x for x in gk.tasveer_jaanch(JAR, world) if "farsh" in x], [])
        floor = dd.jagahen(world)["farsh"]
        self.assertEqual((floor.door(50, 98 * .5625), floor.door(50, 3 * .5625)), (0.0, 0.0))
        self.assertGreater(floor.door(50, 50 * .5625), 5)

    def test_what_a_part_takes_from_the_ground_lies_beside_that_part(self):
        world = dairy()
        world["areas"]["farsh"]["aur"] = [NEECHE]
        try:
            game = gk.banao(JAR)
        except gk.NahiKhel:
            game = gk.duniya(JAR)
        got, places = gk.manch(game, world), dd.jagahen(world)
        whose, naam = gk._kiska(game, "dhool@farsh"), {h["id"]: h["kahan"] for h in game["hisse"]}
        spots = got["jagah"]["farsh"]["spots"]["dhool"]
        self.assertEqual(len({naam[f] for f in whose.values()}), 3)
        for i, f in whose.items():
            mine = places[naam[f]].door(*spots[i])
            self.assertLessEqual(mine, min(places[n].door(*spots[i]) for n in ("Bharne wala", "Pilane wala", "Dhone wala")) + 6, (i, naam[f]))

    def test_few_that_are_counted_are_drawn_as_large_as_their_places_hold_them(self):
        """Film a of 11.7.2 in rehearsal (31 December 2026): "RuBP ke paanch carbon mein CO₂ ka ek carbon juda" was told of a molecule as large as a fingernail in a picture of the whole cycle."""
        world, one = dairy(), deepcopy(JAR)
        for row in one["jagah"].values():                            # one jar's round
            row["hai"] = {t: 1 for t in row["hai"]}
        game = gk.duniya(one)
        bada, there = gk.ginti_ka_naap(game, world)
        by = {t: bada["cheez"][t]["r"] / c["r"] for t, c in game["cheez"].items()}
        self.assertEqual(len({round(v, 1) for v in by.values()}), 1)      # all by one measure
        self.assertGreater(min(by.values()), 1.3)
        self.assertEqual({n: sum(map(len, row["spots"].values())) for n, row in there["jagah"].items() if n in ("almaari", "nal")}, {"almaari": 1, "nal": 1})
        for row in there["jagah"].values():                          # and none lies on another
            lie = [(x, y, bada["cheez"][t]["r"]) for t, q in row["spots"].items() for x, y in q]
            self.assertTrue(all(((x - u) ** 2 + (y - v) ** 2) ** .5 >= .9 * (r + z) for i, (x, y, r) in enumerate(lie) for u, v, z in lie[i + 1:]))
        many = {**game, "hisse": [{**h, "leta": {k: 40 for k in h["leta"]}} for h in game["hisse"]]}      # where a part takes forty at once they stay as they were
        self.assertEqual(gk.ginti_ka_naap(many, world)[0]["cheez"], game["cheez"])

    def test_the_eyes_find_the_other_piece_and_nothing_else(self):
        """Where OpenCV is not installed (the gates' machines, on which no test may be skipped) the eyes find no other piece, and say nothing of one."""
        import numpy as np
        from PIL import Image, ImageDraw
        from bie.brain import aankh
        world = dairy()
        im = Image.new("RGB", (1280, 720), (168, 214, 120))
        draw = ImageDraw.Draw(im)
        colours = {"almaari": (190, 60, 40), "Bharne wala": (40, 80, 180), "mez": (230, 190, 40), "Pilane wala": (120, 50, 150), "tokri": (90, 60, 30), "Dhone wala": (20, 120, 120), "nal": (200, 200, 210), "truck": (60, 60, 60),
                   "Shutter": (160, 110, 60), "sadak": (110, 110, 115)}
        for n, colour in colours.items():
            draw.polygon([(x * 12.8, y * 7.2) for x, y in world["areas"][n]["poly"]], fill=colour)
        got = aankh.zameen(np.asarray(im), world["areas"], "farsh")
        if not importlib.util.find_spec("cv2"):
            self.assertEqual(got, [])
            return
        self.assertEqual(len(got), 1)
        floor = dd.Jagah("farsh", (50, 5), world["areas"]["farsh"]["poly"], got)
        self.assertEqual(floor.door(20, 95 * .5625), 0.0)
        self.assertEqual(aankh.zameen(np.asarray(im), {k: v for k, v in world["areas"].items() if k != "farsh"}, "farsh"), [])


if __name__ == "__main__":
    unittest.main()
