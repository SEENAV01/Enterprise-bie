"""A moment at which something is swapped for another picture of itself is found (bie/brain/jhatka.py, NIYAM TG-272)."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from bie.brain import jhatka, tukde

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = np = None


def _ground(seed):
    rng = np.random.default_rng(seed)
    return np.clip(130 + cv2.GaussianBlur(rng.normal(0, 90, (540, 960, 3)).astype(np.float32), (0, 0), 3), 0, 255)


def _way(n, swap=None):
    """A ball that goes over a ground; from picture ``swap`` on the ground is drawn anew."""
    one, two, out = _ground(1), _ground(2), []
    for k in range(n):
        f = (one if swap is None or k < swap else .4 * one + .6 * two).copy()
        cv2.circle(f, (100 + 24 * k, 270), 40, (20, 20, 200), -1)
        out.append(f.astype(np.uint8))
    return out


class Jhatka(unittest.TestCase):
    def test_a_ground_that_is_swapped_is_found_and_a_thing_that_goes_is_none(self):
        if cv2 is None:
            return self.assertEqual(jhatka.jhatke([]), [])
        self.assertEqual(jhatka.jhatke(_way(24)), [])
        found = jhatka.jhatke(_way(24, 11))
        self.assertEqual([j["kahan"] for j in found], [11])
        self.assertGreater(found[0]["jagahen"], 20)
        self.assertEqual(jhatka.jhatke(_way(3, 1)), [])

    def test_a_film_s_ways_are_read_from_state_to_state(self):
        if cv2 is None:
            return self.assertEqual(jhatka.raaste({"S1|0": ["a.png", "b.png"]}, "/nowhere", {}), [])
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "pictures").mkdir()
            (d / "tween").mkdir()
            pictures = _way(14, 13)                  # the second state is not what the way led to
            cv2.imwrite(str(d / "pictures" / "a.png"), pictures[0])
            cv2.imwrite(str(d / "pictures" / "b.png"), pictures[-1])
            files = []
            for k, f in enumerate(pictures[1:-1], 1):
                files.append(str(d / "tween" / f"a__b~b-{k:02d}.webp"))
                cv2.imwrite(files[-1], f, [cv2.IMWRITE_WEBP_QUALITY, 90])
            (d / "tween.json").write_text(json.dumps({f"{d / 'pictures' / 'a.png'}|{d / 'pictures' / 'b.png'}": files}), encoding="utf-8")
            found = jhatka.padho(d, {"lines": {"S1|0": ["a.png", "b.png"], "S2|0": ["b.png", "a.png"]}})
            self.assertEqual([(j["line"], j["se"], j["tak"]) for j in found], [("S1|0", "a__b~b-12.webp", "b.png"), ("S2|0", "b.png", "a__b~b-12.webp")])
            self.assertEqual(jhatka.padho(d / "nowhere", {"lines": {}}), [])

    def test_where_a_thing_breaks_at_one_stroke_is_no_fault(self):
        if cv2 is None:
            return self.assertEqual(jhatka.jhatke([]), [])
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            n = tukde.KITNE + 2
            pictures = _way(n, 1 + round(tukde.SHURU * (tukde.KITNE + 1)))
            files = []
            for k, f in enumerate(pictures):
                files.append(d / ("a.png" if k == 0 else "b.png" if k == n - 1 else f"a__b~b-{k:02d}.png"))
                cv2.imwrite(str(files[-1]), f)
            made = {f"{files[0]}|{files[-1]}": [str(f) for f in files[1:-1]]}
            self.assertEqual(jhatka.raaste({"S1|0": ["a.png", "b.png"]}, d, made, ["S1|0"]), [])
            self.assertEqual(len(jhatka.raaste({"S1|0": ["a.png", "b.png"]}, d, made, [])), 1)


if __name__ == "__main__":
    unittest.main()
