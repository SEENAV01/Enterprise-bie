"""What breaks off falls, what stands in a river is carried off, and what stands on its own goes on its own (bie/brain/tukde.py, parat.py; NIYAM TG-269, 2 January 2027). A box on a shelf, a mug, a raft: our own drawings."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import beech, parat, tukde  # noqa: E402

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = np = None


def kamra():
    out = np.full((540, 960, 3), (205, 214, 218), np.float32)
    out[430:] = (120, 138, 150)
    out += cv2.GaussianBlur(np.random.default_rng(3).normal(0, 9, out.shape).astype(np.float32), (0, 0), 2)
    out[200:216, 300:660] = (60, 70, 80)
    return np.clip(out, 0, 255).astype(np.uint8)


def dabba(image, x, y, w=0.0, size=(120, 90), rang=(40, 90, 200)):
    """A box with a bright band, its middle at x, y, turned by ``w`` degrees."""
    out = image.copy()
    for (a, b), c in ((size, rang), ((size[0], 16), (70, 200, 230)), ((20, size[1]), (30, 50, 120))):
        cv2.fillConvexPoly(out, np.round(cv2.boxPoints(((x, y), (a, b), w))).astype(np.int32), c, cv2.LINE_AA)
    return out


class ItFalls(unittest.TestCase):
    def setUp(self):
        if cv2 is not None:
            self.room = kamra()
            self.up, self.down = dabba(self.room, 480, 155), dabba(self.room, 560, 400)

    def test_what_is_gone_above_and_come_below_is_one_piece(self):
        if cv2 is None:
            return self.assertEqual(beech.banao("a", "b")[0], [])
        got = tukde.jode(self.up, self.down, [self.room], [])
        (p,) = got["tukde"]
        self.assertLess(np.hypot(*(p["ca"] - [480, 155])), 8)
        self.assertLess(np.hypot(*(p["cb"] - [560, 400])), 8)
        self.assertTrue(p["gira"])

    def test_it_falls_ever_quicker_whole_and_ends_as_the_second_has_it(self):
        if cv2 is None:
            return self.assertEqual(beech.banao("a", "b")[0], [])
        at = tukde.girao(self.up, self.down, tukde.jode(self.up, self.down, [self.room], []))
        self.assertEqual(int(np.abs(at(0.1).astype(int) - self.up).max()), 0)          # it holds until it lets go
        self.assertLess(np.abs(at(1.0).astype(int) - self.down).mean(), .5)
        red = lambda f: (np.linalg.norm(f.astype(float) - (40, 90, 200), axis=2) < 40)
        y, n = [], []
        for u in (.3, .5, .7, .9):
            m = red(at(tukde.SHURU + tukde.GIRE * u))
            y.append(float(np.where(m)[0].mean()))
            n.append(int(m.sum()))
        steps = np.diff(y)
        self.assertTrue((steps > 0).all() and (np.diff(steps) > 0).all(), y)
        self.assertLess(max(n) / min(n), 1.25)                                          # one box, neither two nor half of one

    def test_what_only_changes_its_colour_has_not_fallen(self):
        if cv2 is None:
            return self.assertEqual(beech.banao("a", "b")[0], [])
        self.assertIsNone(tukde.jode(self.up, dabba(self.room, 480, 155, rang=(40, 180, 60)), [self.room], []))
        self.assertIsNone(tukde.jode(self.up, self.room, [], [self.room]))

    def test_a_bar_that_parts_goes_about_its_two_ends(self):
        if cv2 is None:
            return self.assertEqual(beech.banao("a", "b")[0], [])
        room = np.clip(self.room.astype(int), 0, 255).astype(np.uint8)
        bar = lambda image, p, q: cv2.line(image.copy(), p, q, (40, 70, 110), 22, cv2.LINE_AA)
        whole, parted = bar(room, (240, 120), (720, 120)), bar(bar(room, (240, 120), (400, 330)), (720, 120), (560, 330))
        got = tukde.jode(whole, parted, [room], [])
        self.assertEqual(len(got["tukde"]), 2)
        self.assertEqual(sorted(np.sign(p["w"]) for p in got["tukde"]), [-1, 1])
        for p in got["tukde"]:
            self.assertAlmostEqual(abs(np.degrees(p["w"])), 52.7, delta=7)

    def test_it_is_asked_for_only_where_the_line_tells_of_it(self):
        if cv2 is None:
            return self.assertEqual(beech.banao("a", "b")[0], [])
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            for name, image in (("r", self.room), ("a", self.up), ("b", self.down)):
                cv2.imwrite(f"{d}/{name}.png", image)
            how = lambda **more: beech.banao(f"{d}/a.png", f"{d}/b.png", **more)[1]["how"]
            self.assertEqual(how(gire=([f"{d}/r.png"], [])), "tukde")
            self.assertNotEqual(how(), "tukde")


class TheRiver(unittest.TestCase):
    def test_what_stands_in_it_goes_down_and_along(self):
        if cv2 is None:
            return self.assertEqual(beech.banao("a", "b")[0], [])
        sea = kamra()
        sea[300:] = (130, 120, 60)
        raft = dabba(sea, 600, 330, size=(150, 110))
        jal = np.array([[0, 300], [959, 300], [959, 539], [0, 539]])
        got = tukde.bahta(raft, sea, [], [sea], jal)
        self.assertEqual(got["taraf"], -1 if jal[:, 0].mean() < 480 else 1)
        at = tukde.bahao(raft, sea, got)
        red = lambda s: int((np.linalg.norm(at(s).astype(float) - (40, 90, 200), axis=2) < 40).sum())
        n = [red(s) for s in (0, .35, .55, 1)]
        self.assertTrue(n[0] > n[1] > n[2] >= n[3] == 0, n)
        self.assertIsNone(tukde.bahta(raft, sea, [], [sea], None))

    def test_the_states_before_and_after(self):
        maps = {"worlds": {"x": {"haalat_raah": {"n-1|n-4": ["n-2", "n-3"]}}}}
        self.assertEqual(beech.kram(maps, "n-2", "n-3"), (["n-1"], ["n-4"]))
        self.assertEqual(beech.kram(maps, "n-4", "n-3"), (["n-1", "n-2"], []))
        self.assertEqual(beech.kram(maps, "z", "n-3"), ((), ()))


class OnItsOwn(unittest.TestCase):
    def test_a_thing_that_is_the_same_there_goes_as_it_is(self):
        if cv2 is None:
            return self.assertEqual(beech.banao("a", "b")[0], [])
        room = kamra()
        a, b = (cv2.circle(room.copy(), c, 46, (28, 28, 30), -1, cv2.LINE_AA) for c in ((400, 300), (430, 350)))
        poly = lambda x, y: np.array([[x + 46 * np.cos(w), y + 46 * np.sin(w)] for w in np.linspace(0, 6.1, 30)])
        self.assertLess(np.hypot(*(parat.wahi(a, b, poly(400, 300)) - [30, 50])), 1.5)
        things = parat.cheezein(a, b, {"Gola": poly(400, 300)}, {"Gola": poly(430, 350)})
        self.assertEqual([c["wahi"] for c in things], [True])
        at, raah = parat.alag(a, b, things, {"Gola": poly(400, 300)}, {"Gola": poly(430, 350)}, [0, .5, 1])
        dark = at(.5).max(2) < 90
        ys, xs = np.where(dark & (np.hypot(*(np.mgrid[0:540, 0:960] - np.array([325, 415])[:, None, None])) < 90))
        self.assertAlmostEqual(xs.mean(), 415, delta=2)
        self.assertAlmostEqual(np.ptp(xs) / np.ptp(ys), 1, delta=.06)                   # round all the way
        self.assertEqual(len(raah["Gola"]), 3)

    def test_what_shrinks_takes_its_new_form_and_leaves_no_ghost(self):
        if cv2 is None:
            return self.assertEqual(beech.banao("a", "b")[0], [])
        room = kamra()
        a, b = dabba(room, 480, 340, size=(200, 180)), dabba(room, 480, 400, size=(120, 60))
        box = lambda x, y, w, h: np.array([[x - w / 2, y - h / 2], [x + w / 2, y - h / 2], [x + w / 2, y + h / 2], [x - w / 2, y + h / 2]])
        one, two = {"Dabba": box(480, 340, 200, 180)}, {"Dabba": box(480, 400, 120, 60)}
        things = parat.cheezein(a, b, one, two)
        self.assertEqual([(c["naam"], c["wahi"]) for c in things], [("Dabba", False)])
        at, _ = parat.alag(a, b, things, one, two, [0, 1])
        above = at(.6)[252:275, 400:560].astype(int)                                     # where it was and is no more
        self.assertLess(np.abs(above - room[252:275, 400:560]).mean(), 6)

    def test_what_spreads_or_stands_still_is_no_body_that_goes(self):
        if cv2 is None:
            return self.assertEqual(beech.banao("a", "b")[0], [])
        room = kamra()
        a, b = dabba(room, 480, 400, size=(120, 60)), dabba(room, 480, 380, size=(260, 110))
        box = lambda w, h, y: np.array([[480 - w / 2, y - h / 2], [480 + w / 2, y - h / 2], [480 + w / 2, y + h / 2], [480 - w / 2, y + h / 2]])
        self.assertEqual(parat.cheezein(a, b, {"Geela": box(120, 60, 400)}, {"Geela": box(260, 110, 380)}), [])
        self.assertEqual(parat.cheezein(a, a, {"Geela": box(120, 60, 400)}, {"Geela": box(120, 60, 400)}), [])


if __name__ == "__main__":
    unittest.main()
