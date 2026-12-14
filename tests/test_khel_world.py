"""Part 6, step 5, part 2: a game's world made by code from the film's picture, its map and the brain's points
(``bie.brain.khel_world``). The test world is 11.6's: the passed film k18's map of Figure 11.7 and its picture, and the
plan the brain is asked to give (fixtures/khel/world-11.6). Code must put the places where the demo's hand put them,
keep chips apart, faces on their speakers, beads inside their fields, views phone-sized, and turn a cut part into spin
frames. Runs with or without OpenCV (the CI runners have none: then the film map's own areas are all there is)."""
import copy
import json
import math
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from PIL import Image  # noqa: E402

from bie.brain import chhaya_film, khel, khel_world  # noqa: E402

FIX = ROOT / "tests" / "fixtures" / "khel"
DEMO = FIX / "demo-11.6"
PLAN = json.loads((FIX / "world-11.6" / "plan.json").read_text(encoding="utf-8"))
FILM = json.loads((FIX / "world-11.6" / "film-map.json").read_text(encoding="utf-8"))
FORM = json.loads((DEMO / "khel.json").read_text(encoding="utf-8"))


def _cut(folder: Path) -> dict:
    """What the studio's part cutter (SAM + LaMa, on the VM) hands over, made here from the demo's own sprites."""
    pics = DEMO / "pics"
    head = Image.open(pics / "atp-spin.webp").convert("RGBA").crop((0, 0, 197, 137))
    head.save(folder / "atp-head.png")
    Image.open(pics / "pq.png").save(folder / "pq.png")
    plate = Image.open(pics / "thylakoid.webp").convert("RGBA")
    plate.alpha_composite(Image.open(pics / "pqcover.png").convert("RGBA"), (392, 352))
    plate.convert("RGB").save(folder / "plate.png")
    return {"plate": str(folder / "plate.png"),
            "parts": {"atp-head": {"file": str(folder / "atp-head.png"), "box": [1041 / 16, 731 / 9, 1238 / 16, 868 / 9]},
                      "pq": {"file": str(folder / "pq.png"), "box": [392 / 16, 352 / 9, 508 / 16, 428 / 9]}}}


class TheWorld(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        t = Path(cls.tmp.name)
        (t / "assets" / "pics").mkdir(parents=True)
        (t / "cut").mkdir()
        Image.open(DEMO / "pics" / "thylakoid.webp").save(t / "assets" / "pics" / "thylakoid.webp")
        cls.assets = t / "assets"
        cls.report = []
        cls.world = khel_world.build(PLAN, t / "assets" / "pics" / "thylakoid.webp", film_world=FILM, cutter=False,
                                     cut=_cut(t / "cut"), assets=cls.assets, report=cls.report)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_the_plan_is_sound(self):
        self.assertEqual(khel_world.plan_problems(PLAN, FILM), [])
        self.assertEqual(self.report, [])

    def test_places_land_where_the_hand_put_them(self):
        hand = FORM["world"]["places"]
        for k, p in self.world["places"].items():
            self.assertLess(math.hypot(p["x"] - hand[k]["x"], p["y"] - hand[k]["y"]), 30, k)
        # a named point of the film is where its arrow lands; the place is the thing's middle (PS II's point is its top)
        self.assertGreater(self.world["places"]["ps2"]["y"], khel_world.units(FILM["at"]["PS II"])[1] + 50)

    def test_name_chips_cover_no_other_chip(self):
        chips = []
        for p in self.world["places"].values():
            if p.get("label"):
                w = khel_world.chip_width(p["name"])
                chips.append([p["label"][0] - w / 2, p["label"][1] - 19, p["label"][0] + w / 2, p["label"][1] + 19])
                self.assertTrue(0 <= chips[-1][0] and chips[-1][2] <= 1600 and 0 <= chips[-1][1] and chips[-1][3] <= 900)
        for i, a in enumerate(chips):
            for b in chips[i + 1:]:
                self.assertFalse(khel_world._overlap(a, b), (a, b))
        self.assertNotIn("label", self.world["places"]["crack"])        # a hidden place shows no name

    def test_faces_sit_on_their_speakers(self):
        P = self.world["places"]
        for who, place in (("ps2", "ps2"), ("b6f", "b6f"), ("ps1", "ps1"), ("nadpr", "fnr")):
            x, y, s = self.world["faces"][who]
            self.assertLess(abs(x - P[place]["x"]), P[place]["r"], who)
            self.assertLess(y, P[place]["y"], who)                       # on the upper part
            self.assertTrue(0.8 <= s <= 1.45, who)
        self.assertEqual(self.world["faces"]["wall"][:2], khel_world.units(PLAN["faces"]["wall"]))

    def test_beads_wait_inside_their_fields_and_off_the_edges(self):
        lumen = [khel_world.units(q) for q in FILM["areas"]["Lumen"]["poly"]]
        R = self.world["regions"]
        self.assertGreaterEqual(len(R["lumen"]["slots"]), 8)
        for x, y in R["lumen"]["slots"]:
            self.assertTrue(khel_world._inside(lumen, x, y), (x, y))
        for r in R.values():
            for x, y in r["slots"]:
                self.assertTrue(khel_world.EDGE <= x <= 1600 - khel_world.EDGE and y <= 900 - khel_world.EDGE, (x, y))
        self.assertEqual(len(R["stroma"]["points"]), 3)                  # the stroma above and below the sac
        for x, y in R["stroma"]["slots"]:
            for k, p in self.world["places"].items():
                if not p.get("hidden"):
                    self.assertGreater(math.hypot(x - p["x"], y - p["y"]), 30, (k, x, y))

    def test_views_hold_their_places_and_fit_a_phone(self):
        P = self.world["places"]
        for cam, group in PLAN["cams"].items():
            x, y, w, h = self.world["cams"][cam]
            self.assertLessEqual(h, khel_world.PHONE_H, cam)
            self.assertTrue(x >= 0 and y >= 0 and x + w <= 1600 and y + h <= 900, cam)
            for g in group:
                self.assertTrue(x <= P[g]["x"] <= x + w and y <= P[g]["y"] <= y + h, (cam, g))

    def test_a_view_too_tall_for_a_phone_is_named(self):
        plan = copy.deepcopy(PLAN)
        plan["places"].append({"id": "top", "name": "Roshni", "at": [50, 4]})
        plan["cams"]["all-up-down"] = ["top", "atp-head"]
        report = []
        khel_world.build(plan, self.assets / "pics" / "thylakoid.webp", film_world=FILM, cutter=False, report=report)
        self.assertTrue(any("all-up-down" in r and "split it" in r for r in report), report)

    def test_a_part_the_cutter_missed_plays_a_stand_in(self):
        report = []
        with tempfile.TemporaryDirectory() as t:
            Image.open(DEMO / "pics" / "thylakoid.webp").save(Path(t) / "thylakoid.webp")
            w = khel_world.build(PLAN, Path(t) / "thylakoid.webp", film_world=FILM, cutter=False, assets=Path(t), report=report)
            self.assertTrue(any("part pq: not cut" in r for r in report), report)
            self.assertTrue((Path(t) / w["parts"]["pq"]["src"]).exists())
            self.assertTrue((Path(t) / w["parts"]["atp-head"]["strip"]["src"]).exists())

    def test_the_cut_parts_carry_and_turn(self):
        pq, head = self.world["parts"]["pq"], self.world["parts"]["atp-head"]
        self.assertEqual(pq["kind"], "carrier")
        self.assertEqual(pq["home"], [450.0, 390.0])
        self.assertTrue((self.assets / pq["src"]).exists() and (self.assets / pq["plate"]["src"]).exists())
        st = head["strip"]
        strip = Image.open(self.assets / st["src"])
        self.assertEqual(strip.size, (197 * st["n"], 137))
        sprite = Image.open(self.assets / head["plate"]["src"]).convert("RGBA")
        frames = [strip.crop((i * 197, 0, (i + 1) * 197, 137)).convert("RGBA") for i in range(st["n"])]
        self.assertEqual(frames[0].split()[3].tobytes(), sprite.split()[3].tobytes())   # its outline, always
        self.assertEqual(frames[5].split()[3].tobytes(), sprite.split()[3].tobytes())
        self.assertNotEqual(frames[4].tobytes(), frames[0].tobytes())                              # and it turns

    def test_the_pair_waits_on_its_spots(self):
        pair = self.world["pair"]
        self.assertEqual(pair["start"], "ps2")
        self.assertEqual(pair["spots"]["pq"], [self.world["places"]["pq"]["x"], self.world["places"]["pq"]["y"]])
        self.assertEqual(pair["spots"]["ps2up"], khel_world.units([21, 20]))

    def test_the_demo_plays_on_the_world_code_made(self):
        form = copy.deepcopy(FORM)
        form["world"] = self.world
        self.assertEqual(khel.problems(form, None), [])
        out = self.assets / "game.html"
        rep = khel.build(form, out, assets=self.assets)
        self.assertGreater(rep["bytes"], 500_000)
        self.assertIn("spin-atp-head", json.dumps(self.world))


class TheCheckTool(unittest.TestCase):
    """tools/khel_check.py as the maker runs it: the form without a world, the world plan and the film's folder."""

    def run_check(self, plan: dict, form: dict) -> tuple[int, str]:
        import contextlib
        import io
        sys.path.insert(0, str(ROOT / "tools"))
        import khel_check
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            (t / "film" / "pictures").mkdir(parents=True)
            (t / "film" / "maps.json").write_text(json.dumps({"worlds": {FILM["name"]: FILM}}), encoding="utf-8")
            Image.open(DEMO / "pics" / "thylakoid.webp").convert("RGB").save(t / "film" / "pictures" / (FILM["picture"] + ".jpg"))
            (t / "plan.json").write_text(json.dumps(plan), encoding="utf-8")
            (t / "form.json").write_text(json.dumps(form), encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = khel_check.main([str(t / "form.json"), "--plan", str(t / "plan.json"), "--film", str(t / "film")])
            return code, out.getvalue()

    def test_the_demo_form_checks_clean_on_a_world_code_built(self):
        form = {k: v for k, v in FORM.items() if k != "world"}
        code, out = self.run_check(PLAN, form)
        self.assertEqual(code, 0, out)

    def test_a_world_the_film_does_not_have_is_named(self):
        plan = dict(PLAN, film_world="Chloroplast (Figure 11.2)")
        code, out = self.run_check(plan, {k: v for k, v in FORM.items() if k != "world"})
        self.assertEqual(code, 1)
        self.assertIn("film_world 'Chloroplast (Figure 11.2)' is not a world", out)

    def test_percent_points_and_pads_at_places(self):
        form = {k: v for k, v in FORM.items() if k != "world"}
        form = json.loads(json.dumps(form))
        form["units"] = "percent"
        for b in form["beats"]:
            for pad in b.get("pads") or []:            # the maker names where a pad sits, or gives percent
                if pad["id"] in ("cf0", "pq"):
                    pad.pop("x"), pad.pop("y")
                    pad["at"] = {"cf0": "atp-base", "pq": "pq"}[pad["id"]]
                else:
                    pad["x"], pad["y"] = round(pad["x"] / 16, 2), round(pad["y"] / 9, 2)
            for a in b.get("do") or []:
                for arg in a.values():
                    if isinstance(arg, dict):
                        for k in ("from", "to", "at"):
                            if isinstance(arg.get(k), list):
                                arg[k] = [round(arg[k][0] / 16, 2), round(arg[k][1] / 9, 2)]
            if isinstance(b.get("from"), list):
                b["from"] = [b["from"][0] / 16, b["from"][1] / 9]
            if isinstance(b.get("show"), list):
                b["show"] = [[q[0] / 16, q[1] / 9] for q in b["show"]]
        world = khel_world.build(PLAN, DEMO / "pics" / "thylakoid.webp", film_world=FILM, cutter=False)
        placed = khel_world.place_form(form, world)
        self.assertNotIn("units", placed)
        path = next(b for b in placed["beats"] if b.get("key") == "path")
        cf0 = next(p for p in path["pads"] if p["id"] == "cf0")
        self.assertEqual([cf0["x"], cf0["y"]], [world["places"]["atp-base"]["x"], world["places"]["atp-base"]["y"]])
        wall = next(p for p in path["pads"] if p["id"] == "wall")
        self.assertEqual([wall["x"], wall["y"]], [800.0, 650.0])
        self.assertAlmostEqual(path["show"][1][0], 1143, delta=1)
        self.assertEqual(khel.problems(placed, None), [])


class TypedBeads(unittest.TestCase):
    """A field's beads may be any molecule of the kit (a cycle's CO₂ or ATP pool), H⁺ when the plan says nothing."""

    def test_a_field_of_co2_beads(self):
        plan = copy.deepcopy(PLAN)
        plan["regions"][1]["bead"] = "CO2"
        self.assertEqual(khel_world.plan_problems(plan, FILM), [])
        world = khel_world.build(plan, DEMO / "pics" / "thylakoid.webp", film_world=FILM, cutter=False)
        self.assertEqual(world["regions"]["stroma"]["bead"], "CO2")
        self.assertNotIn("bead", world["regions"]["lumen"])
        form = dict(FORM, world=world)
        self.assertIn("CO2", khel._kit_subset(form)["molecules"])
        plan["regions"][1]["bead"] = "sugar"
        self.assertTrue(any("bead 'sugar' is not in BIE's molecule kit" in p for p in khel_world.plan_problems(plan, FILM)))


class OpenGround(unittest.TestCase):
    def test_two_pools_on_open_ground_keep_their_beads_apart(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as t:
            pic = Path(t) / "plain.png"
            Image.new("RGB", (1600, 900), (236, 226, 204)).save(pic)       # an empty field, like open stroma
            plan = {"schema": khel_world.PLAN, "film_world": "x", "places": [{"id": "enz", "name": "RuBisCO", "at": [70, 50]}],
                    "regions": [{"id": "co2", "name": "CO2", "at": [[15, 30]], "bead": "CO2"},
                                {"id": "atp", "name": "ATP", "at": [[15, 75]], "bead": "ATP", "r": 6}],
                    "faces": {"enz": "enz"}, "cams": {}}
            self.assertEqual(khel_world.plan_problems(plan, {}), [])
            w = khel_world.build(plan, pic, film_world={}, cutter=False)
        co2, atp = w["regions"]["co2"]["slots"], w["regions"]["atp"]["slots"]
        self.assertGreaterEqual(len(co2), 8)
        self.assertGreaterEqual(len(atp), 6)
        for x, y in co2:
            self.assertLessEqual(math.hypot(x - 240, y - 270), 8 / 100 * 1600 + 1)
        for x, y in atp:
            self.assertLessEqual(math.hypot(x - 240, y - 675), 6 / 100 * 1600 + 1)


class Walls(unittest.TestCase):
    def test_a_walls_lines_reach_the_world_in_picture_units(self):
        # Navin, 14 December 2026: a wrong shot hits the thick wall the heading teaches; a right one is never stopped
        from PIL import Image
        with tempfile.TemporaryDirectory() as t:
            pic = Path(t) / "plain.png"
            Image.new("RGB", (1600, 900), (236, 226, 204)).save(pic)
            plan = {"schema": khel_world.PLAN, "film_world": "x", "places": [
                {"id": "enz", "name": "RuBisCO", "at": [70, 50]},
                {"id": "w", "name": "Wall", "at": [42, 70], "hidden": True, "wall": True,
                 "paths": [[[42, 0], [42, 42]], [[42, 56], [42, 100]]], "thick": 30}],
                    "regions": [], "faces": {"enz": "enz"}, "cams": {}}
            w = khel_world.build(plan, pic, film_world={}, cutter=False)
        wall = w["places"]["w"]
        self.assertTrue(wall["wall"] and wall["hidden"])
        self.assertEqual(wall["paths"], [[[672.0, 0.0], [672.0, 378.0]], [[672.0, 504.0], [672.0, 900.0]]])
        self.assertEqual(wall["thick"], 30.0)


class ThePlanChecks(unittest.TestCase):
    def test_each_fault_is_named(self):
        bad = copy.deepcopy(PLAN)
        bad["places"][0]["film"] = "PS 2"
        bad["places"][1].pop("film")
        bad["cams"]["left"].append("nowhere")
        bad["pair"]["start"] = "moon"
        bad["faces"]["ghost"] = "nobody"
        got = "\n".join(khel_world.plan_problems(bad, FILM))
        for want in ("'PS 2'", "place pq: needs at", "cam left: 'nowhere'", "pair: start", "face ghost"):
            self.assertIn(want, got)


class TheSpin(unittest.TestCase):
    def test_frame_zero_is_the_sprite_and_the_loop_closes(self):
        import numpy as np
        img = Image.new("RGBA", (60, 40), (0, 0, 0, 0))
        px = img.load()
        for y in range(5, 35):
            for x in range(10, 50):
                if (x - 30) ** 2 / 400 + (y - 20) ** 2 / 225 <= 1:
                    px[x, y] = (40 + 4 * (x % 9), 80, 160 + 3 * (y % 7), 255)
        strip = khel_world.spin_strip(img, 8)
        frames = [np.asarray(strip.crop((i * 60, 0, (i + 1) * 60, 40))).astype(int) for i in range(8)]
        self.assertTrue((frames[0] == np.asarray(img)).all())
        # each step changes the picture a little, and the last steps back towards the first (no jump at the loop)
        d = [np.abs(frames[i] - frames[(i + 1) % 8]).mean() for i in range(8)]
        self.assertLess(max(d), 4 * min(x for x in d if x > 0) + 1)


if __name__ == "__main__":
    unittest.main()
