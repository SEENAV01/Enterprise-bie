"""The photo-look manch inside a BIE film (Navin, 25 December 2026, 20:32: "Photo jaisa look cahhiye jisme cheejen code
se chale"): a shot of visual type "manch" is checked, built into a stage by film_build and drawn live by the player."""
import json
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for one in (str(ROOT), str(ROOT / "tools"), str(ROOT / "tests")):
    if one not in sys.path:
        sys.path.insert(0, one)

from bie.brain import studio_film  # noqa: E402
from test_manch import SCENE, pictures_in  # noqa: E402

LINES = ["Aapki train sau kilometre per ghanta se chal rahi hai, aur bagal ki patri par doosri train assi se.",
         "Par aapki khidki se doosri train dheere dheere peeche khisakti dikhti hai."]


def film_with(scene: dict) -> dict:
    return {"title": "manch", "look": "", "shots": [{"id": "k6", "title": "Do trainein", "key": "Aapki nazar se doosri ki chaal",
                                                   "covers": [1, 2], "visual": {"type": "manch", "manch": scene},
                                                   "sentences": [{"roman": r, "voice": r} for r in LINES]}]}


class Checks(unittest.TestCase):
    def test_a_good_scene_has_no_problems(self):
        self.assertEqual(studio_film.manch_problems(SCENE, 2), [])

    def test_a_wrong_model_mover_line_or_rider_is_named(self):
        self.assertIn("no gati model", studio_film.manch_problems(dict(SCENE, gati="nahin_hai"), 2)[0])
        bad = dict(SCENE, movers=[dict(SCENE["movers"][0], cheez="cycle")],
                   cams=[{"line": 5, "mode": "follow", "mover": "apni"}])
        found = " | ".join(studio_film.manch_problems(bad, 2))
        self.assertIn("not a thing of the gati model", found)
        self.assertIn("line 5", found)
        self.assertIn("rides 'apni'", found)

    def test_a_manch_shot_moves_on_every_line(self):
        found = studio_film.problems(film_with(SCENE), {})
        self.assertFalse([p for p in found if "nothing moves" in p or "sentences move" in p], found)
        self.assertFalse([p for p in found if "visual.type must be" in p], found)

    def test_a_shot_without_its_stage_is_missing(self):
        self.assertEqual(studio_film.missing_stages(film_with(SCENE), {}), ["k6"])
        self.assertEqual(studio_film.missing_stages(film_with(SCENE), {"k6": {"plate": "x"}}), [])


class Built(unittest.TestCase):
    def test_the_player_draws_the_stage_and_its_clock_runs(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        import film_build
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            pics = pictures_in(base)
            (base / "film.json").write_text(json.dumps(film_with(SCENE), ensure_ascii=False), encoding="utf-8")
            (base / "spec.json").write_text(json.dumps({"film": "film.json", "out": "out", "cache": "cache",
                                                        "manch_pictures": {k: p.name for k, p in pics.items()}}),
                                            encoding="utf-8")
            report = film_build.build(base / "spec.json")
            self.assertEqual(report["missing"], [])
            page = Path(report["page"])
            data = page.read_text(encoding="utf-8")
            self.assertIn('"stage"', data)
            with sync_playwright() as pw:
                browser = pw.chromium.launch()
                tab = browser.new_page(viewport={"width": 1280, "height": 900})
                errors = []
                tab.on("pageerror", lambda e: errors.append(str(e)))
                tab.goto(page.as_uri())
                tab.wait_for_timeout(600)
                tab.click("#play")
                shots = []
                for wait in (1.2, 2.4):
                    time.sleep(wait)
                    shots.append(tab.locator("#world canvas.mstage").screenshot())
                browser.close()
            self.assertEqual(errors, [])
            from io import BytesIO
            from PIL import Image
            first, second = (Image.open(BytesIO(s)).convert("RGB") for s in shots)
            w, h = first.size
            for y in (0.1, 0.5, 0.95):                                       # sky, tracks and crop all drawn
                self.assertGreater(sum(first.getpixel((w // 2, int(y * h)))), 90, y)
            clock = (0, 0, int(w * 0.25), int(h * 0.16))                    # the clock and the view in the corner
            self.assertNotEqual(first.crop(clock).tobytes(), second.crop(clock).tobytes())


if __name__ == "__main__":
    unittest.main()
