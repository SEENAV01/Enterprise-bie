"""The photo-look manch (Navin, 25 December 2026, 20:32: "Photo jaisa look chahiye jisme cheejen code se chale"): Codex's
movers cut from their plain ground, trains put together to their true length, every place from the gati model."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for one in (str(ROOT), str(ROOT / "tools")):
    if one not in sys.path:
        sys.path.insert(0, one)

from PIL import Image, ImageDraw  # noqa: E402

from bie.brain import manch  # noqa: E402
if str(ROOT / "tests") not in sys.path:
    sys.path.insert(0, str(ROOT / "tests"))
import claude_gati  # noqa: E402


def setUpModule():          # Claude's models of 2.1 and 2.2 (tests/claude_gati.py)
    claude_gati.start()


def tearDownModule():
    claude_gati.stop()


def coach_on(ground=(255, 255, 255), size=(230, 60)):
    """A red coach with white windows on a plain ground, as Codex draws a mover alone."""
    im = Image.new("RGB", (size[0] + 40, size[1] + 40), ground)
    d = ImageDraw.Draw(im)
    d.rectangle((20, 20, 20 + size[0], 20 + size[1]), fill=(200, 40, 40))
    for k in range(5):
        d.rectangle((40 + k * 40, 30, 60 + k * 40, 45), fill=(214, 228, 240))     # pale windows, the coach's own
    d.rectangle((60, 5, 90, 19), outline=(60, 60, 60), width=2)                    # a pantograph frame on the roof
    return im


class Regions(unittest.TestCase):
    def test_regions_are_found_with_scipy_or_without_it(self):
        # the canonical gate's machine has no scipy (26 December 2026): Pillow's flood fill finds the regions there
        import numpy as np
        from unittest import mock
        mask = np.zeros((6, 8), bool)
        mask[0:2, 0:3] = True                    # one region
        mask[4:6, 1] = True                      # a second
        mask[3, 5:8] = True                      # a third, touching the second only at a corner
        mask[4, 4] = True                        # a fourth: corners do not join
        for blocked in (False, True):
            with mock.patch.dict(sys.modules, {"scipy": None, "scipy.ndimage": None} if blocked else {}):
                labels, count = manch._label(mask)
            self.assertEqual(count, 4, blocked)
            self.assertEqual(len({labels[0, 0], labels[1, 2]}), 1)
            self.assertEqual(len({labels[0, 0], labels[4, 1], labels[3, 6], labels[4, 4]}), 4)
            self.assertEqual(int(labels[~mask].max()), 0)


class Cut(unittest.TestCase):
    def test_the_ground_goes_and_the_things_own_white_stays(self):
        im = manch.cut(coach_on(), feather=0)
        self.assertEqual(im.size, (231, 76))                 # cropped to the coach and its pantograph
        self.assertEqual(im.getpixel((5, 25))[:3], (200, 40, 40))
        self.assertEqual(im.getpixel((55, 6))[3], 0)          # the ground shut inside the frame goes
        self.assertEqual(im.getpixel((25, 30))[3], 255)       # a pale window, shut in by the coach, stays
        grey = manch.cut(coach_on(ground=(200, 201, 203)), feather=0)
        self.assertEqual(grey.size, (231, 76))                # a studio grey ground goes too


class Train(unittest.TestCase):
    def test_a_train_is_as_long_as_its_model_says(self):
        engine, coach = manch.cut(coach_on(size=(200, 64))), manch.cut(coach_on())
        t = manch.train(engine, coach, 260, 10)
        # 11 coaches of 23 m with 0.6 m between, and the engine of 20 m: within one coach of 260 m
        self.assertLess(abs(t.width / 10 - 260), 23)
        self.assertEqual(manch.train(engine, coach, 20, 10).width, manch.to_length(engine, 20, 10).width)

    def test_the_prompts_are_a_picture_job(self):
        import vm_image
        data = manch.prompts(["plate-rail2", "engine-red", "coach-red", "cab-yellow"])
        self.assertEqual(len(vm_image.load_prompts(json.dumps(data))["prompts"]), 4)
        for p in data["prompts"]:
            self.assertIn("No text", p["prompt"])
        self.assertIn("empty", manch.PLATES["rail2"])


def field_with_track(w=800, h=450, rails=(0.53, 0.55)):
    """A plate as Codex drew it on 25 December 2026: a noisy field, a grey ballast band and two rails across it."""
    import numpy as np
    rng = np.random.default_rng(7)
    a = (rng.normal(0, 18, (h, w, 3)) + (110, 150, 80)).clip(0, 255).astype("uint8")
    im = Image.fromarray(a)
    d = ImageDraw.Draw(im)
    d.rectangle((0, int(rails[0] * h) - 4, w, int(rails[1] * h) + 14), fill=(170, 168, 160))
    for r in rails:
        d.rectangle((0, int(r * h) - 1, w, int(r * h) + 1), fill=(90, 60, 45))
    return im


class Plate(unittest.TestCase):
    def test_the_rails_are_found_where_they_run_across(self):
        found = manch.rails(field_with_track(), keep=2)
        self.assertEqual(len(found), 2)
        for got, want in zip(found, (0.53, 0.55)):
            self.assertLess(abs(got - want), 0.012)

    def test_a_second_track_is_laid_behind_from_the_plates_own(self):
        # Codex drew one track where two were asked; the far one is the plate's own band, smaller, above it
        plate = field_with_track()
        two = manch.add_track(plate, (0.515, 0.59), 0.44, 0.85, feather=0.004)
        self.assertEqual(two.size, plate.size)
        found = manch.rails(two, keep=4)
        self.assertEqual(sum(1 for y in found if y < 0.51), 2)                 # the far track's two rails
        self.assertEqual(sum(1 for y in found if 0.52 < y < 0.56), 2)          # the near track untouched
        self.assertEqual(two.getpixel((10, int(0.8 * 450))), plate.getpixel((10, int(0.8 * 450))))


class Tracks(unittest.TestCase):
    def test_two_rails_close_together_are_one_track_and_a_far_one_is_laid(self):
        plate = field_with_track()
        self.assertEqual(len(manch.tracks(plate)), 1)
        two, lines, info = manch.lay_tracks(plate, 2)
        self.assertTrue(info["laid_far"])
        self.assertEqual(len(manch.tracks(two)), 2)
        self.assertLess(abs(lines["near"] - 0.551), 0.01)                     # the wheels on the nearer rail
        self.assertLess(lines["far"], lines["near"] - 0.02)
        one, lines1, info1 = manch.lay_tracks(plate, 1)                         # one lane: nothing laid
        self.assertFalse(info1["laid_far"])
        self.assertEqual(set(lines1), {"near"})

    def test_the_plates_own_track_stays_near_when_the_laid_one_is_all_a_search_finds(self):
        # job ph18d: after laying, a second search found only the laid track and both lanes went onto it
        from unittest import mock
        plate = field_with_track()
        own = manch.tracks(plate)
        calls = []
        def search(im):
            calls.append(1)
            return own if len(calls) == 1 else [(0.49, 0.495)]                 # later searches see only the laid one
        with mock.patch.object(manch, "tracks", search):
            two, lines, info = manch.lay_tracks(plate, 2)
        self.assertTrue(info["laid_far"])
        self.assertLess(abs(lines["near"] - own[0][1] - 0.001), 1e-3)
        self.assertLess(lines["far"], lines["near"] - 0.02)


def pictures_in(base: Path) -> dict:
    field_with_track(1672, 941).save(base / "plate.png")
    coach_on().save(base / "coach.png")
    coach_on(size=(200, 64)).save(base / "engine.png")
    coach_on(ground=(250, 250, 250), size=(180, 70)).save(base / "car.png")
    return {"plate": base / "plate.png", "coach": base / "coach.png", "engine": base / "engine.png", "car": base / "car.png"}


SCENE = {"gati": "keph102_2_1", "plate": "plate", "from": 0,
         "movers": [{"id": "bagal", "cheez": "bagal", "lane": "far", "engine": "engine", "coach": "coach", "naam": "doosri"},
                    {"id": "apni", "cheez": "apni", "lane": "near", "engine": "engine", "coach": "coach", "naam": "aapki"}],
         "cams": [{"line": 0, "mode": "ground", "w": 115}, {"line": 1, "mode": "follow", "mover": "apni", "offset": -70, "w": 115}],
         "views": [{"line": 0, "text": "Kisaan ki nazar se"}], "cards": [{"line": 1, "text": "80 − 100 = −20 km/h"}],
         "marks": {"number_line": {"y": 0.78, "zero": 60}, "clock": True, "graph": {"x_min": 0, "x_max": 460}}}


class Stage(unittest.TestCase):
    def test_one_colour_is_one_stretch_of_time_and_the_game_has_the_same(self):
        """NIYAM TG-125: the driver thinks (0.2 s), the brake works (4 s), the car stands: three colours, on the road and on both graphs, and the same three where the child draws that graph himself."""
        from bie.brain import rekha_khel
        alone = {**SCENE, "gati": "keph102_2_4", "movers": [{"id": "g", "cheez": "gaadi_r", "lane": "near", "engine": "car", "naam": "gaadi"}], "marks": {"graph": {}}}
        alone.pop("cams"), alone.pop("cards")
        with tempfile.TemporaryDirectory() as d:
            (m,), two = manch.stage(alone, pictures_in(Path(d)), claude_gati._real("keph102_2_4"))["movers"], manch.stage(SCENE, pictures_in(Path(d)))["movers"]
        self.assertEqual([h[:2] for h in m["hisse"]], [[0.0, 0.2], [0.2, 4.2], [4.2, 6.0]])
        self.assertEqual([h[2] for h in m["hisse"]], list(rekha_khel.RANG[:3]))
        self.assertFalse(any("hisse" in q for q in two))             # two things are told apart by their own colours
        model = claude_gati._real("keph102_2_2")                     # BIE's own model of 2.2
        self.assertEqual([h[:2] for h in rekha_khel.rang(model, "paidal")], [[0.0, 240.0], [240.0, 360.0], [360.0, 600.0]])      # to the shop, there, and home: its few steps of starting are no stretches
        self.assertEqual(rekha_khel.rang(model, "gaadi"), [])        # one way of going: the thing keeps its own colour

    def test_the_stage_carries_the_plate_the_movers_and_the_models_motion(self):
        from bie.brain.saancha import gati
        with tempfile.TemporaryDirectory() as d:
            st = manch.stage(SCENE, pictures_in(Path(d)))
        self.assertTrue(st["plate"].startswith("data:image/jpeg;base64,"))
        self.assertEqual(set(st["tracks"]), {"near", "far"})
        self.assertEqual([m["id"] for m in st["movers"]], ["bagal", "apni"])
        apni = next(m for m in st["movers"] if m["id"] == "apni")
        self.assertLess(abs(apni["length_m"] - 260), 23.6)                       # the model's own length, within a coach
        model = gati.lao("keph102_2_1")
        t0, t1, c = st["gati"]["apni"][0]
        self.assertAlmostEqual(sum(ci * 7 ** i for i, ci in enumerate(c)), float(gati.x(model, "apni", 7)))
        self.assertEqual(st["layers"][0]["speed"], 0.25)
        self.assertEqual(st["cams"][1]["mode"], "follow")

    def test_one_picture_is_a_whole_mover(self):
        scene = dict(SCENE, movers=[{"id": "apni", "cheez": "apni", "engine": "car"}])
        with tempfile.TemporaryDirectory() as d:
            st = manch.stage(scene, pictures_in(Path(d)))
        self.assertAlmostEqual(st["movers"][0]["length_m"], 260, delta=0.2)
        self.assertEqual(set(st["tracks"]), {"near"})


def span_on_white(w=500, h=200):
    """A bridge span as Codex is asked to draw it: a truss above a deck, two piers in a river, white all round."""
    im = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 160, w, h), fill=(120, 90, 60))                      # the river, across the whole bottom
    for x in (20, w - 40):
        d.rectangle((x, 110, x + 20, 160), fill=(150, 150, 150))          # the piers
    d.rectangle((0, 100, w, 110), fill=(70, 75, 80))                      # the deck
    for k in range(0, w, 50):                                             # the truss
        d.line((k, 100, k + 25, 30), fill=(70, 75, 80), width=5)
        d.line((k + 25, 30, k + 50, 100), fill=(70, 75, 80), width=5)
    d.rectangle((10, 26, w - 10, 34), fill=(70, 75, 80))                  # the top chord
    return im


class Fixture(unittest.TestCase):
    def test_the_deck_is_found_above_the_piers_and_the_span_repeats_to_length(self):
        sprite = manch.cut(span_on_white(), shut_in=1.0)
        top = 200 - sprite.height                                          # the cut drops the white above the truss
        self.assertLess(abs(manch.deck_row(sprite) * sprite.height + top - 100), 3)
        strip = manch.fixture_strip(span_on_white(), 400)
        self.assertEqual(strip["spans"], 8)                                # 400 m of 50 m spans
        self.assertTrue(strip["img"].startswith("data:image/png;base64,"))
        self.assertGreater(strip["h_m"], 10)


def field_with_road(w=800, h=450, road=(0.6, 0.66)):
    """A road plate: a noisy field, a grey asphalt band across it."""
    import numpy as np
    rng = np.random.default_rng(3)
    a = (rng.normal(0, 14, (h, w, 3)) + (100, 150, 70)).clip(0, 255).astype("uint8")
    im = Image.fromarray(a)
    ImageDraw.Draw(im).rectangle((0, int(road[0] * h), w, int(road[1] * h)), fill=(105, 106, 108))
    return im


class Roof(unittest.TestCase):
    def test_a_buildings_roof_is_found_against_the_sky(self):
        im = Image.new("RGB", (800, 450), (150, 190, 235))
        ImageDraw.Draw(im).rectangle((60, 90, 260, 405), fill=(200, 196, 188))       # the building, roof at 90 px
        ImageDraw.Draw(im).rectangle((0, 405, 800, 450), fill=(180, 150, 110))        # the ground
        self.assertLess(abs(manch.roof_row(im) - 90 / 450), 0.01)


class TheRoad(unittest.TestCase):
    def test_the_road_is_the_even_grey_band_not_a_hazy_tree_line(self):
        im = Image.new("RGB", (800, 450), (170, 200, 235))
        d = ImageDraw.Draw(im)
        for x in range(0, 800, 40):                                                 # a hazy, uneven tree line
            d.rectangle((x, 240, x + 22, 262), fill=(150, 155, 150))
            d.rectangle((x + 22, 240, x + 40, 262), fill=(205, 210, 215))
        d.rectangle((0, 262, 800, 290), fill=(100, 150, 60))                        # field
        d.rectangle((0, 290, 800, 312), fill=(128, 128, 130))                       # the road
        d.rectangle((0, 312, 800, 450), fill=(95, 145, 55))
        lanes = manch.road_lanes(im, 2)
        self.assertTrue(290 / 450 < lanes["far"] < lanes["near"] < 312 / 450, lanes)


class LoneRail(unittest.TestCase):
    def test_a_track_whose_second_rail_is_faint_is_still_a_track_and_a_far_one_is_laid(self):
        im = Image.new("RGB", (800, 450), (150, 190, 235))
        d = ImageDraw.Draw(im)
        d.rectangle((0, 225, 800, 450), fill=(110, 150, 70))                        # field
        d.rectangle((0, 236, 800, 262), fill=(150, 145, 140))                       # ballast
        d.line((0, 241, 800, 241), fill=(40, 35, 30), width=2)                      # a strong rail
        d.line((0, 247, 800, 247), fill=(118, 113, 108), width=1)                   # a faint one
        (near,) = manch.tracks(im)
        self.assertLess(abs(near[0] - 242 / 450), 0.006)
        plate, lines, laid = manch.lay_tracks(im, 2)
        self.assertTrue(laid["laid_far"])
        self.assertLess(lines["far"], lines["near"])


class Kinds(unittest.TestCase):
    def test_a_things_kind_is_read_from_its_name_and_each_gets_its_own_look(self):
        self.assertEqual([manch.kind_of(n) for n in ("Aapki train (100 km per ghanta)", "Car (Fig. 2.1)", "Bus (12 m)",
                                                     "Cycle wala", "Ball (Example 2.3)", "Ghar se dukaan jaata aadmi")],
                         ["train", "car", "bus", "cycle", "ball", "person"])
        self.assertIsNone(manch.kind_of("Ruler (Example 2.7)"))
        self.assertTrue(manch.KINDS["person"].get("turns"))                   # a person walking back turns round
        model = {"cheezein": {"a": {"naam": "Car 1"}, "b": {"naam": "Car 2"}, "r": {"naam": "Ruler"}}}
        looks = manch.looks_for(model, ["a", "b", "r"])
        self.assertEqual([x[1] for x in looks[:2]], ["car-red", "car-blue"])
        self.assertIsNone(looks[2])

    def test_a_roads_lanes_are_found_on_its_plate(self):
        lanes = manch.road_lanes(field_with_road())
        self.assertLess(abs(lanes["near"] - (0.6 + 0.75 * 0.06)), 0.01)
        self.assertLess(lanes["far"], lanes["near"])
        with self.assertRaises(ValueError):
            manch.road_lanes(field_with_road(road=(0.6, 0.6)))                 # a field with no road


class Scene(unittest.TestCase):
    def test_every_frame_comes_from_the_gati_model(self):
        import film_manch
        from bie.brain.saancha import gati
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            Image.new("RGB", (1672, 941), (120, 160, 90)).save(base / "plate.jpg")
            coach_on().save(base / "coach.png")
            coach_on(size=(200, 64)).save(base / "engine.png")
            scene = {"plate": "plate.jpg", "gati": "keph102_2_1", "seconds": 2,
                     "movers": [{"id": "apni", "cheez": "apni", "engine": "engine.png", "coach": "coach.png", "cut": True}],
                     "camera": [{"from": 0, "mode": "fixed", "c": 60, "w": 140}],
                     "layers": [{"top": 0, "bottom": 0.45, "speed": 0.25}, {"top": 0.45, "bottom": 1, "speed": 1}]}
            spec = film_manch.build(scene, base, base / "out", 10)
            model = gati.lao("keph102_2_1")
            self.assertEqual(len(spec["frames"]), 21)
            self.assertAlmostEqual(spec["frames"][10]["x"]["apni"], float(gati.x(model, "apni", 1)))
            self.assertAlmostEqual(spec["frames"][10]["v"]["apni"] * 3.6, 100)
            self.assertTrue((base / "out" / "apni.png").is_file() and (base / "out" / "manch.html").is_file())
            self.assertEqual(json.loads((base / "out" / "spec.json").read_text())["layers"][0]["speed"], 0.25)   # far fields slide slower


class Drawn(unittest.TestCase):
    def test_every_band_of_the_plate_is_drawn_and_the_riding_camera_moves_it(self):
        # 26 December 2026: a band's fade cleared the band (destination-in empties all outside the filled shape), so the
        # track and the crop below the sky were black, and the frame was not cleared, so labels smeared over each other
        try:
            import playwright.sync_api  # noqa: F401
        except ImportError:
            self.skipTest("playwright is not installed here")
        import film_manch
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            field_with_track(1672, 941).save(base / "plate.jpg")
            coach_on().save(base / "coach.png")
            coach_on(size=(200, 64)).save(base / "engine.png")
            scene = {"plate": "plate.jpg", "gati": "keph102_2_1", "seconds": 1, "tracks": {"near": 0.55, "far": 0.5},
                     "movers": [{"id": "apni", "cheez": "apni", "engine": "engine.png", "coach": "coach.png", "cut": True}],
                     "camera": [{"from": 0, "mode": "follow", "mover": "apni", "offset": -40, "w": 120}],
                     "layers": [{"top": 0, "bottom": 0.45, "speed": 0.25}, {"top": 0.45, "bottom": 0.62, "speed": 1},
                                {"top": 0.62, "bottom": 1, "speed": 1.3}]}
            out = base / "out"
            spec = film_manch.build(scene, base, out, 2)
            self.assertEqual(film_manch.render(out, spec, 2), 3)
            first, last = (Image.open(out / "frames" / f"f000{i}.png").convert("RGB") for i in (0, 2))
            for y in (100, 400, 650):                                              # sky, track and crop all drawn
                self.assertGreater(sum(first.getpixel((640, y))), 120, y)
            self.assertNotEqual(first.crop((0, 600, 1280, 720)).tobytes(), last.crop((0, 600, 1280, 720)).tobytes())


if __name__ == "__main__":
    unittest.main()
