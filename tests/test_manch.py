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


def coach_on(ground=(255, 255, 255), size=(230, 60)):
    """A red coach with white windows on a plain ground, as Codex draws a mover alone."""
    im = Image.new("RGB", (size[0] + 40, size[1] + 40), ground)
    d = ImageDraw.Draw(im)
    d.rectangle((20, 20, 20 + size[0], 20 + size[1]), fill=(200, 40, 40))
    for k in range(5):
        d.rectangle((40 + k * 40, 30, 60 + k * 40, 45), fill=(214, 228, 240))     # pale windows, the coach's own
    d.rectangle((60, 5, 90, 19), outline=(60, 60, 60), width=2)                    # a pantograph frame on the roof
    return im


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
