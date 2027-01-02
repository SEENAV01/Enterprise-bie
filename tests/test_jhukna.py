"""One thing, one picture: a rod that bends under what hangs from it and breaks is the first picture's all the way (bie/brain/jhukna.py, NIYAM TG-271)."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from bie.brain import beech, jhukna, tukde

try:
    import cv2
    import numpy as np
except ImportError:                                  # without the library the fallback is what is asserted
    cv2 = np = None

W, H = beech.W, beech.H
TEK, POLY = (170, 790), [[9.0, 27.5], [91.0, 27.5], [91.0, 33.2], [9.0, 33.2]]


def _wall(seed=1):
    rng = np.random.default_rng(seed)
    out = np.full((H, W, 3), (196, 198, 200), np.float32) + cv2.GaussianBlur(rng.normal(0, 30, (H, W, 1)).astype(np.float32), (0, 0), 3)[..., None]
    out[440:] = out[440:] * .7
    for x0, x1 in ((60, TEK[0]), (TEK[1], 900)):
        out[178:500, x0:x1] = (60, 70, 150) + rng.normal(0, 5, (322, x1 - x0, 3))
    return out


def _rod(seed=2):
    """The rod on a ground of its own, and where it is."""
    rng = np.random.default_rng(seed)
    bark = np.float32((50, 75, 105)) + cv2.GaussianBlur(rng.normal(0, 160, (H, W)).astype(np.float32), (0, 0), 2)[..., None]
    m = np.zeros((H, W), np.float32)
    m[152:178, 88:872] = 1
    return bark, m


def _bent(most, grain=2, pail=None):
    """A state as a painter draws it: bent by ``most``, its bark drawn anew; ``pail``: how full what hangs there is, None for a ball."""
    out, (bark, m) = _wall(), _rod(grain)
    xx, yy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
    c = sum(TEK) // 2
    out = np.ascontiguousarray(out)
    cv2.line(out, (c, 176 + int(most)), (c, 250 + int(most)), (90, 110, 120), 3)
    if pail is None:
        cv2.circle(out, (c, 280 + int(most)), 32, (40, 40, 44), -1, cv2.LINE_AA)
    else:
        y0, y1 = 250 + int(most), 390 + int(most)
        cv2.rectangle(out, (c - 60, y0), (c + 60, y1), (225, 222, 228), -1)
        level = int(y1 - 8 - (y1 - y0 - 16) * pail)
        if pail:
            cv2.rectangle(out, (c - 54, level), (c + 54, y1 - 8), (170, 130, 90), -1)
        cv2.rectangle(out, (c - 60, y0), (c + 60, y1), (150, 150, 160), 2)
    go = jhukna.rekha(np.arange(W, dtype=np.float32), *map(float, TEK), float(most)).astype(np.float32)
    a = cv2.remap(m, xx, yy - go[None], cv2.INTER_LINEAR)[..., None]
    return np.clip(out * (1 - a) + cv2.remap(bark, xx, yy - go[None], cv2.INTER_LINEAR) * a, 0, 255).astype(np.uint8)


def _broken(grain=5, pail=False):
    out, (bark, m) = _wall(), _rod(grain)
    c = sum(TEK) / 2
    out = np.ascontiguousarray(out)
    for x, sign in ((TEK[0], 1), (TEK[1], -1)):
        half = m.copy()
        half[:, int(c):] *= sign < 0
        half[:, :int(c)] *= sign > 0
        move = jhukna._mod(np.radians(50) * sign, np.array([x, 178.0]), np.array([x, 178.0]))
        a = cv2.warpAffine(half, move, (W, H))[..., None]
        out = out * (1 - a) + cv2.warpAffine(bark, move, (W, H), borderMode=cv2.BORDER_REFLECT) * a
    out = np.ascontiguousarray(out)
    if not pail:
        cv2.circle(out, (int(c), 455), 32, (40, 40, 44), -1, cv2.LINE_AA)
    else:
        box = cv2.boxPoints(((c + 10, 440), (120, 140), 80)).astype(np.int32)
        cv2.fillPoly(out, [box], (225, 222, 228))
        cv2.polylines(out, [box], True, (150, 150, 160), 2)
    return np.clip(out, 0, 255).astype(np.uint8)


def _px(q):
    return np.array(beech._px(q), float)


class Jhukna(unittest.TestCase):
    def setUp(self):
        self.bina = cv2 is None

    def test_the_line_of_a_loaded_beam(self):
        if self.bina:
            return self.assertEqual(jhukna.karo("/nowhere", {}, []), [])
        x = np.array([170.0, 480.0, 790.0, 90.0, 325.0, 635.0])
        y = jhukna.rekha(x, 170.0, 790.0, 40.0)
        self.assertAlmostEqual(y[0], 0)
        self.assertAlmostEqual(y[1], 40.0)
        self.assertAlmostEqual(y[2], 0)
        self.assertLess(y[3], 0)                     # its free end goes up
        self.assertAlmostEqual(y[4], y[5])
        self.assertAlmostEqual(y[4], 40 * (3 * .25 - 4 * .25 ** 3))

    def test_how_far_it_has_bent_is_read_from_the_later_pictures(self):
        if self.bina:
            return self.assertEqual(jhukna.karo("/nowhere", {}, []), [])
        got = jhukna.dekho([_bent(0), _bent(24, 3), _bent(60, 4), _broken()], _px(POLY))
        self.assertEqual(len(got["kitna"]), 3)
        self.assertAlmostEqual(got["kitna"][1], 24, delta=3)
        self.assertAlmostEqual(got["kitna"][2], 60, delta=3)
        self.assertAlmostEqual(got["tek"][0], TEK[0], delta=12)
        self.assertAlmostEqual(got["tek"][1], TEK[1], delta=12)
        self.assertIsNone(jhukna.dekho([_bent(0), _bent(0), _broken()], _px(POLY)))                        # none of them bent
        self.assertIsNone(jhukna.dekho([_bent(0), _bent(24)], _px([[20, 20], [60, 20], [60, 60], [20, 60]])))      # no rod

    def test_one_bark_all_the_way_and_the_ball_keeps_its_form(self):
        if self.bina:
            return self.assertEqual(jhukna.karo("/nowhere", {}, []), [])
        first = _bent(0)
        got = jhukna.poora([first, _bent(24, 3), _bent(60, 4), _broken()], _px(POLY))
        half = got["at"](1, .5)
        most = (got["kitna"][1] + got["kitna"][2]) / 2
        down = int(round(most))
        c = sum(TEK) // 2
        ball = slice(252 + down, 308 + down), slice(c - 20, c + 20)
        self.assertLess(np.abs(half[ball].astype(int) - first[252:308, c - 20:c + 20].astype(int)).mean(), 8)
        x = 320                                      # the bark of a place on the rod is the first's, gone down as the law says
        y = jhukna.rekha(np.array([float(x)]), *got["got"]["tek"], most)[0]
        seen = half[int(158 + y):int(172 + y), x - 12:x + 12].astype(int)
        mine = first[158:172, x - 12:x + 12].astype(int)
        drawn = _bent(60, 4)[158 + 40:172 + 40, x - 12:x + 12].astype(int)
        self.assertLess(np.abs(seen - mine).mean(), np.abs(seen - drawn).mean())
        self.assertLess(np.abs(seen - mine).mean(), 12)

    def test_it_breaks_into_its_own_halves_and_they_lie_where_the_last_picture_shows_them(self):
        if self.bina:
            return self.assertEqual(jhukna.karo("/nowhere", {}, []), [])
        last = _broken()
        got = jhukna.poora([_bent(0), _bent(24, 3), _bent(60, 4), last], _px(POLY))
        self.assertEqual([h["sign"] for h in got["adhe"]], [1, -1])
        for h in got["adhe"]:
            self.assertAlmostEqual(abs(np.degrees(h["w"])), 50, delta=5)
        end = got["toot"](1.5)
        self.assertLess(np.abs(cv2.GaussianBlur(end, (0, 0), 6).astype(int) - cv2.GaussianBlur(last, (0, 0), 6).astype(int)).mean(), 5)
        early = got["toot"](.02)                     # at once it is two, and the ball not yet on the floor
        self.assertLess(early[300:360, sum(TEK) // 2 - 10:sum(TEK) // 2 + 10].mean(), 90)
        self.assertIsNone(jhukna.poora([_bent(0), _bent(24, 3), _bent(60, 4), _wall().clip(0, 255).astype(np.uint8)], _px(POLY)))      # no halves: not this way

    def test_a_vessel_fills_and_tips_over(self):
        if self.bina:
            return self.assertEqual(jhukna.karo("/nowhere", {}, []), [])
        c = sum(TEK) / 2
        box = lambda y: [[(c - 60) / 9.6, (250 + y) / 5.4], [(c + 60) / 9.6, (250 + y) / 5.4], [(c + 60) / 9.6, (390 + y) / 5.4], [(c - 60) / 9.6, (390 + y) / 5.4]]
        lies = (cv2.boxPoints(((c + 10, 440), (120, 140), 80)) / [9.6, 5.4]).tolist()
        places = [{"Balti": _px(box(0))}, {}, {}, {"Balti": _px(lies)}]      # at the pictures half-way no eye has looked
        got = jhukna.poora([_bent(0, 2, 0), _bent(24, 3, .5), _bent(60, 4, 1), _broken(5, True)], _px(POLY), places)
        high = got["got"]["bhar"]
        self.assertIsNotNone(high)
        self.assertGreater(high[0], high[1] + 20)
        self.assertGreater(high[1], high[2] + 20)
        water = lambda p, most: int((np.abs(p[250 + int(most):390 + int(most), int(c) - 50:int(c) + 50].astype(int) - [170, 130, 90]).max(2) < 30).sum())
        one, two, three = (water(got["at"](0, s), got["kitna"][1] * s) for s in (.25, .6, .95))
        self.assertLess(one, two)
        self.assertLess(two, three)
        self.assertIsNotNone(jhukna._palat(got["got"], _px(lies)))

    def test_the_line_s_pictures_are_made_once_and_the_ways_between_them_are_of_one_thing(self):
        if self.bina:
            return self.assertEqual(jhukna.karo("/nowhere", {}, []), [])
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            names = [f"x-{k}" for k in (1, 2, 3, 4)]
            for n, p in zip(names, [_bent(0), _bent(24, 3), _bent(60, 4), _broken()]):
                cv2.imwrite(str(d / f"{n}.png"), p)
            area = {"poly": POLY, "share": 4.0}
            maps = {"worlds": {"W": {"picture": "x-1", "at": {"Danda": [50, 30]}, "areas": {"Danda": area}, "haalat_at": {"x-4": {"areas": {}}}, "haalat_raah": {"x-1|x-4": ["x-2", "x-3"]}}}}
            done = jhukna.karo(d, maps, [names])
            self.assertEqual(done[0]["danda"], "Danda")
            before = {n: (d / f"{n}.png").read_bytes() for n in names}
            self.assertLess(np.abs(cv2.imread(str(d / "x-1.png")).astype(int) - cv2.imread(str(d / "jhukna" / "x-1.png")).astype(int)).mean(), 1.5)      # the first is its own self, put together anew
            self.assertNotEqual(before["x-3"], (d / "jhukna" / "x-3.png").read_bytes())
            jhukna.karo(d, maps, [names])
            self.assertEqual(before, {n: (d / f"{n}.png").read_bytes() for n in names})
            frames, note = beech.banao(d / "x-2.png", d / "x-3.png", jagah={"Danda": POLY}, wahan={}, gire=([d / "x-1.png"], [d / "x-4.png"]))
            self.assertEqual((note["how"], len(frames)), ("jhukna", jhukna.JHUKE))
            jump = np.abs(frames[0].astype(int) - cv2.imread(str(d / "x-2.png")).astype(int)).mean()
            self.assertLess(jump, 4)                 # no step from the state to the way that leads on
            self.assertLess(np.abs(frames[-1].astype(int) - cv2.imread(str(d / "x-3.png")).astype(int)).mean(), 4)
            frames, note = beech.banao(d / "x-3.png", d / "x-4.png", jagah={}, wahan={}, gire=([d / "x-1.png", d / "x-2.png"], []))
            self.assertEqual((note["how"], len(frames)), ("jhukna", tukde.KITNE))
            self.assertLess(np.abs(frames[-1].astype(int) - cv2.imread(str(d / "x-4.png")).astype(int)).mean(), 4)
            _, note = beech.banao(d / "x-2.png", d / "x-3.png")                 # a line that does not tell of breaking goes as ever
            self.assertNotEqual(note["how"], "jhukna")
            self.assertTrue(json.loads((d / jhukna.NAAM).read_text(encoding="utf-8")))


class Chhapaka(unittest.TestCase):
    def test_it_rises_falls_and_is_gone(self):
        from bie.brain import chhapaka
        if cv2 is None:
            return self.assertTrue((chhapaka.FOLDER / "1.webp").exists())
        flat = np.full((H, W, 3), 90, np.float32)
        light = [float((chhapaka.chhapaka(flat.copy(), s, 480, 440, 400, 240)[:380].mean(2) > 120).sum()) for s in (.04, .2, .5, 1.5)]
        self.assertLess(light[0], light[1])
        self.assertLess(light[3], light[1] / 4)
        self.assertTrue((chhapaka.chhapaka(flat.copy(), 2.5, 480, 440, 400, 240) == flat).all())
        self.assertTrue((chhapaka.chhapaka(flat.copy(), -.1, 480, 440, 400, 240) == flat).all())


if __name__ == "__main__":
    unittest.main()
