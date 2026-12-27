"""An atom as a real ball: one grey picture, each element's colour by code (bie/brain/goli.py)."""
from __future__ import annotations

import base64
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import goli, studio_film, vastu  # noqa: E402

try:
    import numpy as np
    from PIL import Image, ImageDraw
    TOOLS = True
except ImportError:
    TOOLS = False


@unittest.skipUnless(TOOLS, "numpy and Pillow are not here")
class ABall(unittest.TestCase):
    def pixels(self, address: str):
        return np.asarray(Image.open(io.BytesIO(base64.b64decode(address.split(",", 1)[1]))).convert("RGB")).astype(float)

    def test_each_elements_ball_is_its_own_colour_with_the_pictures_light(self):
        made = {k: self.pixels(goli.rang(*v)) for k, v in studio_film.KIT["elements"].items()}
        n = goli.WIDE
        for name, a in made.items():
            lit, shade = a[n // 4:n // 3, n // 4:n // 3].mean(), a[3 * n // 4:4 * n // 5, 3 * n // 4:4 * n // 5].mean()
            self.assertGreater(lit, shade + 25, name)                          # light from the upper left, shade below right
        red, blue = made["O"].mean(axis=(0, 1)), made["N"].mean(axis=(0, 1))
        self.assertGreater(red[0], 2 * red[2])
        self.assertGreater(blue[2], 1.7 * blue[0])
        self.assertLess(made["C"].mean(), 110)
        self.assertGreater(made["H"].mean(), 190)

    def test_only_the_elements_drawn_are_sent_and_a_change_brings_its_own(self):
        s = {"moves": [{"what": "O2"}], "badle": [{"a": {"parts": [["a", "N", 0, 0, 1]]}, "b": {"parts": [["a", "C", 0, 0, 1], ["b", 0, 0, 1, 1]]}}]}
        kit = studio_film.kit_for([{"sentences": [s]}])
        self.assertEqual(set(kit["goli"]), {"O", "N", "C"})
        self.assertLess(sum(map(len, kit["goli"].values())), 30_000)            # a page stays small

    def test_without_the_picture_the_player_keeps_its_gradient(self):
        goli._shade.cache_clear(), goli.rang.cache_clear()
        try:
            with mock.patch.object(vastu, "picture", lambda name: None):
                self.assertEqual(goli.balls(studio_film.KIT["elements"], [{"parts": [["a", "O", 0, 0, 1]]}]), {})
        finally:
            goli._shade.cache_clear(), goli.rang.cache_clear()
        page = (ROOT / "bie/brain/studio_player.html").read_text(encoding="utf-8")
        self.assertIn("sv('radialGradient',{id:'e-'+k", page)
        self.assertIn("sv('pattern',{id:'e-'+k", page)

    def test_only_one_round_ball_is_taken_and_no_white_comes_with_it(self):
        import vastu_tasveer
        with tempfile.TemporaryDirectory() as d:
            im = Image.new("RGB", (600, 600), "white")
            ImageDraw.Draw(im).ellipse([90, 110, 490, 510], fill=(120, 120, 120))
            im.save(Path(d) / "ball.png")
            got = vastu_tasveer.put_ball(Path(d) / "ball.png", "g", "job", "a ball", folder=Path(d) / "out")
            a = np.asarray(Image.open(Path(d) / "out" / "g.webp").convert("L"))
            self.assertEqual((got["size"], a.shape), ([256, 256], (256, 256)))
            y, x = np.mgrid[0:256, 0:256]
            self.assertLess(a[(x - 127.5) ** 2 + (y - 127.5) ** 2 < 126 ** 2].max(), 150)
            self.assertIn("g", json.loads((Path(d) / "out" / "kahan_se.json").read_text(encoding="utf-8")))
            ImageDraw.Draw(im).rectangle([90, 110, 490, 510], fill=(120, 120, 120))
            im.save(Path(d) / "box.png")
            with self.assertRaises(SystemExit):
                vastu_tasveer.put_ball(Path(d) / "box.png", "b", "job", "a box", folder=Path(d) / "out")


if __name__ == "__main__":
    unittest.main()
