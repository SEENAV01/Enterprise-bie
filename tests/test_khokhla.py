"""What flowing water hollows from below cracks, leans and falls, out of its first picture (bie/brain/khokhla.py, NIYAM TG-271)."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parents[1] / "tools")]

from bie.brain import beech, khokhla  # noqa: E402

try:
    import cv2
    import numpy as np
except ImportError:                                  # without the library the fallback is what is asserted
    cv2 = np = None

W, H = beech.W, beech.H
KINARA = [[0, 8], [48, 8], [48, 80], [30, 90], [0, 98]]
NADI = [[48, 42], [100, 42], [100, 100], [10, 100], [30, 90], [48, 80]]


def _scene(hollow=False, gone=False):
    """A bank of earth with grass on it over a river; ``hollow``: undercut; ``gone``: its outer part has fallen."""
    rng = np.random.default_rng(3)
    grain = lambda s, k: cv2.GaussianBlur(rng.normal(0, k, (H, W)).astype(np.float32), (0, 0), s)[..., None]
    out = np.full((H, W, 3), (226, 222, 216), np.float32)
    out[227:] = np.float32((128, 140, 142)) + grain(4, 60)[227:]
    earth = np.float32((52, 84, 122)) + grain(2.5, 60)
    m = np.zeros((H, W), np.uint8)
    edge = 240 if gone else 460
    cv2.fillPoly(m, [np.int32([[0, 44], [edge, 44], [edge, 432], [290 if not gone else edge - 20, 486], [0, 529]])], 1)
    if hollow:
        cv2.fillPoly(m, [np.int32([[190, 440], [250, 360], [470, 330], [470, 520], [190, 520]])], 0)
        dark = np.zeros((H, W), np.uint8)
        cv2.fillPoly(dark, [np.int32([[190, 440], [250, 360], [380, 342], [380, 440]])], 1)
        out = np.where(dark[..., None] > 0, 18.0, out)
    out = np.where(m[..., None] > 0, earth, out)
    out[30:60, :edge] = np.float32((40, 120, 70)) + grain(1.5, 30)[30:60, :edge]
    return np.clip(out, 0, 255).astype(np.uint8)


def _px(q):
    return np.array(beech._px(q), float)


class Khokhla(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.got = khokhla.poora([_scene(), _scene(True), _scene(gone=True)], _px(KINARA), _px(NADI)) if cv2 is not None else None

    def test_the_states_tell_where_it_is_hollow_and_where_it_breaks(self):
        if cv2 is None:
            return self.assertEqual(khokhla.karo("/nowhere", {}, []), [])
        g = self.got["got"]
        self.assertEqual(g["khokhla"], 1)
        self.assertAlmostEqual(g["edge"], 460, delta=8)
        self.assertAlmostEqual(g["se"], 190, delta=14)
        for x, y in ((250, 360), (330, 349), (420, 337)):
            self.assertAlmostEqual(float(g["chhat"][x]), y, delta=9)
        self.assertAlmostEqual(g["gira"], 240, delta=16)
        self.assertIsNone(khokhla.poora([_scene(), _scene(), _scene(gone=True)], _px(KINARA), _px(NADI)))      # never hollow: not this way
        self.assertIsNone(khokhla.poora([_scene(), _scene(True)], _px(KINARA), _px(NADI)))                     # it does not fall in this line

    def test_every_wave_takes_a_little_and_what_stands_stays_the_same(self):
        if cv2 is None:
            return self.assertEqual(khokhla.karo("/nowhere", {}, []), [])
        at, when, first = self.got["at"], self.got["waqt"], _scene().astype(int)
        earth = lambda p: int((np.abs(p[300:425, 200:455].astype(int) - first[300:425, 200:455]).max(2) < 12).sum())      # what is left of it as it was
        left = [earth(at(t)) for t in (0.0, *(h + .95 for h in when["lehar"]))]
        for a, b in zip(left, left[1:]):
            self.assertGreater(a, b + 300)
        calm = at(when["lehar"][0] - .9)
        self.assertLess(np.abs(calm[60:300, 20:420].astype(int) - first[60:300, 20:420]).mean(), 2)
        for t in (when["khokhla"], when["gira"] - .1, when["ant"]):      # the bank that stays is the first picture's, to the end
            self.assertLess(np.abs(at(t)[70:400, 20:150].astype(int) - first[70:400, 20:150]).mean(), 2)

    def test_it_cracks_leans_and_the_very_piece_falls(self):
        if cv2 is None:
            return self.assertEqual(khokhla.karo("/nowhere", {}, []), [])
        at, when = self.got["at"], self.got["waqt"]
        before, cracked, end = at(when["khokhla"]), at(when["jhuka"]), at(when["ant"])
        self.assertGreater(int((before[100:300, 180:300].mean(2) - cracked[100:300, 180:300].mean(2) > 30).sum()), 200)
        self.assertGreater(end[120:200, 330:440].mean(), 190)            # sky where the piece stood
        green = lambda p: np.argwhere((p[..., 1].astype(int) - p[..., 2] > 25) & (p[..., 1].astype(int) - p[..., 0] > 25) & (np.arange(W)[None] > 290))
        self.assertLess(green(before)[:, 0].mean(), 80)
        self.assertGreater(green(at(when["gira"] + 1.6))[:, 0].mean(), 260)      # its grass has come down with it

    def test_the_same_in_a_mirror(self):
        if cv2 is None:
            return self.assertEqual(khokhla.karo("/nowhere", {}, []), [])
        flip = lambda q: [[100 - x, y] for x, y in q]
        got = khokhla.poora([i[:, ::-1].copy() for i in (_scene(), _scene(True), _scene(gone=True))], _px(flip(KINARA)), _px(flip(NADI)))
        t = self.got["waqt"]["gira"] - .5
        self.assertLess(np.abs(got["at"](t)[:, ::-1].astype(int) - self.got["at"](t).astype(int)).mean(), 6)

    def test_from_the_map_to_the_film_s_pictures_with_their_own_clock(self):
        if cv2 is None:
            return self.assertEqual(khokhla.karo("/nowhere", {}, []), [])
        import film_build
        import film_tween
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            names = ["k-1", "k-2", "k-3"]
            for n, p in zip(names, (_scene(), _scene(True), _scene(gone=True))):
                cv2.imwrite(str(d / f"{n}.png"), p)
            area = lambda q: {"poly": q, "share": beech._hissa(q)}
            maps = {"kaise": "toot", "worlds": {"W": {"picture": "k-1", "at": {}, "areas": {"Kinara": area(KINARA), "Nadi": area(NADI)}, "haalat_at": {"k-3": {"areas": {}}}, "haalat_raah": {"k-1|k-3": ["k-2"]}}}}
            done = khokhla.karo(d, maps, [names])
            self.assertEqual(done[0]["naam"], ["Kinara", "Nadi"])
            before = {n: (d / f"{n}.png").read_bytes() for n in names}
            khokhla.karo(d, maps, [names])
            self.assertEqual(before, {n: (d / f"{n}.png").read_bytes() for n in names})
            (d / "tween").mkdir()
            between = {}
            for a, b in zip(names, names[1:]):
                files, note = film_tween.khud(d / f"{a}.png", d / f"{b}.png", d / "tween", maps)
                self.assertEqual(note["how"], "khokhla")
                clock = json.loads((d / "tween" / f"{a}__{b}~t.json").read_text(encoding="utf-8"))
                self.assertEqual(len(clock["t"]), len(files) + 2)
                self.assertEqual(clock["t"], sorted(clock["t"]))
                between[(a, b)] = [Path(f) for f in files]
            self.assertTrue(list((d / "tween").glob("k-1__k-2~c-*.webp")) and list((d / "tween").glob("k-2__k-3~d-*.webp")))
            clip = film_build.flipbook([d / f"{n}.png" for n in names], between, 14.0, lambda p, w: p.name, par=2.0, gire=9.0)
            self.assertEqual(len(clip["order"]), 14 * clip["fps"])
            shown = [clip["frames"][i] for i in clip["order"]]
            clock = json.loads((d / "tween" / "k-2__k-3~t.json").read_text(encoding="utf-8"))
            word = shown[9 * clip["fps"]]                                # it lets go on its word
            k = 0 if word == "k-2.png" else int(word.split("~b-")[1].split(".")[0])
            self.assertAlmostEqual(clock["t"][k], clock["gira"], delta=.1)
            self.assertIn("~d-", shown[-1])                              # and the river goes on when it is over


if __name__ == "__main__":
    unittest.main()
