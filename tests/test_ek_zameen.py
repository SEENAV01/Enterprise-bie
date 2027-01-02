"""What does not change stands still (bie/brain/ek_zameen.py; NIYAM TG-270, 2 January 2027). Two rough posts and a plank between them: our own drawing."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import ek_zameen  # noqa: E402

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = np = None


def khambe(grain: int, down: int, shift=(0, 0)):
    """Two stone posts, each time with another grain, a plank on them that bends by ``down``, and all of it ``shift``ed."""
    out = np.full((540, 960, 3), (214, 218, 220), np.float32)
    out[400:] = (150, 156, 160)
    rough = cv2.GaussianBlur(np.random.default_rng(grain).normal(0, 60, out.shape[:2]).astype(np.float32), (0, 0), 1.2)[..., None]
    for x in (120, 740):
        out[240:470, x:x + 100] = (128 + rough)[240:470, x:x + 100]
    pts = np.array([[130 + i * 7, 225 + down * (1 - ((i - 50) / 50) ** 2)] for i in range(101)])
    cv2.polylines(out, [np.round(pts).astype(np.int32)], False, (40, 80, 130), 22, cv2.LINE_AA)
    out = np.clip(out, 0, 255).astype(np.uint8)
    return cv2.warpAffine(out, np.float32([[1, 0, shift[0]], [0, 1, shift[1]]]), (960, 540), borderMode=cv2.BORDER_REPLICATE)


class OneGround(unittest.TestCase):
    def test_the_posts_stand_as_they_stood_and_the_plank_has_bent(self):
        if cv2 is None:
            return self.assertEqual(ek_zameen.karo("/", {"worlds": {"x": {"picture": "a"}}}), {})
        one, two = khambe(1, 0), khambe(2, 70, (3, -2))
        (_, got), ((go, share),) = ek_zameen.ek([one, two])
        post = (slice(300, 460), slice(125, 215))
        self.assertGreater(np.abs(two[post].astype(int) - one[post]).mean(), 12)
        self.assertEqual(int(np.abs(got[post].astype(int) - one[post]).max()) // 2, 0)      # to the point
        self.assertAlmostEqual(go, 3.6, delta=.8)
        self.assertLess(share, .35)
        self.assertLess(np.abs(got[290:300, 470:490].astype(int) - np.array([40, 80, 130])).mean(), 30)      # the bent plank is there

    def test_another_picture_is_left_as_it_is(self):
        if cv2 is None:
            return self.assertEqual(ek_zameen.karo("/", {}), {})
        other = np.random.default_rng(4).integers(0, 255, (540, 960, 3)).astype(np.uint8)
        (_, got), told = ek_zameen.ek([khambe(1, 0), other])
        self.assertIs(got, other)
        self.assertEqual(told, [(0.0, 1.0)])

    def test_a_folder_is_done_once(self):
        if cv2 is None:
            return self.assertEqual(ek_zameen.karo("/", {}), {})
        with tempfile.TemporaryDirectory() as folder:
            for name, image in (("p-1", khambe(1, 0)), ("p-2", khambe(2, 40, (2, 1))), ("p-3", khambe(3, 70, (-2, 1)))):
                cv2.imwrite(f"{folder}/{name}.png", image)
            maps = {"worlds": {"Pul": {"picture": "p-1", "haalat_at": {"p-3": {}}, "haalat_raah": {"p-1|p-3": ["p-2"]}}, "Ek": {"picture": "p-1"}}}
            self.assertEqual(sorted(ek_zameen.karo(folder, maps)["Pul"]), ["p-2", "p-3"])
            was = Path(folder, "p-2.png").read_bytes()
            self.assertEqual(ek_zameen.karo(folder, maps), {})
            self.assertEqual(Path(folder, "p-2.png").read_bytes(), was)


if __name__ == "__main__":
    unittest.main()
