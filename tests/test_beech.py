"""The thing itself goes from one drawn state to the other (bie/brain/beech.py; NIYAM TG-248; 2 January 2027). Made-up pictures of no chapter: a ball that is pressed flat, a bar beside it that is pushed down, and a bush whose arms come to hang elsewhere.
Without OpenCV each test holds the module to what it then says, and is over."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from bie.brain import beech  # noqa: E402

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = np = None


def ground():
    y = np.linspace(0, 1, beech.H)[:, None, None]
    rough = cv2.GaussianBlur(np.random.default_rng(7).normal(0, 5, (beech.H, beech.W, 1)).astype(np.float32), (0, 0), 2)[..., None]
    return np.clip(np.float32([214, 222, 226]) - 30 * y + rough, 0, 255).astype(np.uint8)


def ball(image, wide, high, x=380, y=300):
    out = image.copy()
    cv2.ellipse(out, (x, y), (wide, high), 0, 0, 360, (40, 90, 190), -1, cv2.LINE_AA)
    cv2.ellipse(out, (x, y), (wide // 2, high // 2), 0, 0, 360, (60, 170, 230), -1, cv2.LINE_AA)
    return out


def bar(image, y):
    out = image.copy()
    cv2.rectangle(out, (720, y), (840, y + 26), (50, 50, 50), -1)
    return out


def pichkari(image, plate, mouth=520):
    """A syringe that lies: a plate on a rod that goes into a barrel."""
    out = image.copy()
    cv2.rectangle(out, (plate, 285), (mouth + 60, 295), (150, 150, 160), -1)
    cv2.rectangle(out, (plate - 24, 240), (plate, 340), (60, 50, 130), -1)
    cv2.rectangle(out, (mouth, 250), (760, 330), (190, 170, 120), -1)
    cv2.rectangle(out, (mouth, 244), (mouth + 16, 336), (90, 70, 40), -1)
    return out


def gamla(image, hangs):
    """A brown pot with a plant whose two leaves stand, or hang down over its sides."""
    out = image.copy()
    cv2.rectangle(out, (400, 310), (540, 440), (40, 80, 170), -1)
    for k, x in enumerate((430, 450, 470)):
        cv2.line(out, (x, 310), (x - 40 + 40 * k, 190), (50, 140, 60), 14, cv2.LINE_AA)
    for k, (x, y) in enumerate(((404, 330), (500, 330)) if hangs else ((380, 120), (530, 120))):
        cv2.ellipse(out, (x, y), (26, 80), (8 if hangs else -12) * (1 - 2 * k), 0, 360, (60, 170, 70), -1, cv2.LINE_AA)
    return out


def bush(image, up):
    out = image.copy()
    cv2.line(out, (480, 500), (480, 150), (40, 120, 40), 16, cv2.LINE_AA)
    for k, (x, y) in enumerate(((180, 120), (260, 60), (700, 60), (780, 130), (230, 260), (740, 250))):
        foot = (480, 220 + 50 * (k % 3))
        cv2.line(out, foot, (x, y) if up else (480 + (1 if k % 2 else -1) * (30 + 22 * k), 480 - 8 * k), (50, 150 + 8 * k, 60), 26, cv2.LINE_AA)
    return out


def put(folder, name, image):
    cv2.imwrite(str(Path(folder) / name), image)
    return Path(folder) / name


def outline(wide, high, x=380, y=300):
    return [(100 * (x + wide * np.cos(a)) / beech.W, 100 * (y + high * np.sin(a)) / beech.H) for a in np.linspace(0, 2 * np.pi, 40, endpoint=False)]


def reach(frame):
    """How wide and how high the red of the ball is in a frame."""
    ys, xs = np.where((frame[..., 2].astype(int) - frame[..., 0] > 60))
    return int(xs.max() - xs.min()), int(ys.max() - ys.min())


class Strokes(unittest.TestCase):
    def test_the_change_comes_by_strokes_and_what_works_goes_to_and_fro(self):
        self.assertEqual([tuple(round(v, 3) for v in beech.baar_baar(t / 5, 3)) for t in range(6)], [(0.0, 0.0), (0.333, 1.0), (0.333, 0.0), (0.667, 1.0), (0.667, 0.0), (1.0, 1.0)])
        far = [beech.baar_baar(t / 50, 3)[0] for t in range(51)]
        self.assertEqual(far, sorted(far))
        self.assertEqual(beech.baar_baar(1.0, 1), (1.0, 1.0))

    def test_the_map_says_in_how_many(self):
        maps = {"worlds": {"Tyre": {"picture": "t-1", "haalat_baar": {"t-2": 3}}, "Patti": {"picture": "p-1"}}}
        self.assertEqual((beech.baar(maps, "t-2", "t-1"), beech.baar(maps, "p-1", "p-2"), beech.baar({}, "t-2")), (3, 1, 1))


class TheThingItselfGoes(unittest.TestCase):
    def test_from_one_shape_to_the_other_and_nothing_jumps(self):
        with tempfile.TemporaryDirectory() as tmp:
            if cv2 is None:
                self.assertEqual((beech.banao("a", "b")[0], beech.ho_sakta("a", "b"), beech.phoolo("a", "b")), ([], None, []))
                return
            a, b = put(tmp, "a.png", ball(ground(), 120, 120)), put(tmp, "b.png", ball(ground(), 170, 66))
            frames, note = beech.banao(a, b)
            self.assertEqual((len(frames), note["how"]), (beech.KITNE, "kinara"))
            wide, high = zip(*(reach(f) for f in frames))
            self.assertTrue(all(0 <= y - x < 14 for x, y in zip(wide, wide[1:])), wide)
            self.assertTrue(all(0 <= x - y < 14 for x, y in zip(high, high[1:])), high)
            self.assertTrue(beech.ho_sakta(a, b))
            # pressed from inside it goes out a little beyond what it was, and not far
            out = [reach(f)[1] for f in beech.phoolo(a, b)]
            self.assertEqual(len(out), beech.PHOOL)
            self.assertTrue(240 < max(out) < 262, out)
            # where a place of the first picture stands all the way
            way = beech.banao(a, b, jagah={"gola": outline(118, 118)})[1]["raah"]["gola"]
            self.assertEqual(len(way), beech.KITNE + 2)
            self.assertGreater(max(q[0] for q in way[-1]), max(q[0] for q in way[0]) + 3)

    def test_what_works_beside_it_goes_stroke_by_stroke(self):
        with tempfile.TemporaryDirectory() as tmp:
            if cv2 is None:
                self.assertEqual(beech.banao("a", "b", baar=3)[0], [])
                return
            a, b = put(tmp, "a.png", bar(ball(ground(), 170, 66), 120)), put(tmp, "b.png", bar(ball(ground(), 120, 120), 220))
            frames, note = beech.banao(a, b, [(outline(170, 66), outline(120, 120))], baar=3)
            self.assertEqual((len(frames), note["baar"]), (beech.BAAR_KE * 5, 3))
            at = [float(np.where(f[:, 740:820].mean((1, 2)) < 90)[0].mean()) for f in frames]
            ways = [y > x for x, y in zip(at, at[1:]) if x != y]
            self.assertEqual(sum(x != y for x, y in zip(ways, ways[1:])), 4, at)          # down, up, down, up, down
            self.assertLess(at[0], 145)
            self.assertGreater(at[-1], 215)
            high = [reach(f)[1] for f in frames]
            self.assertTrue(all(y - x > -6 for x, y in zip(high, high[1:])), high)         # the ball fills, and never goes back with the bar

    def test_what_slides_into_another_goes_in_as_it_is_and_its_mouth_stays(self):
        """A pump's collar ran along its rod when both were laid on each other as one outline (11.10.4 b, line 28)."""
        with tempfile.TemporaryDirectory() as tmp:
            if cv2 is None:
                self.assertEqual(beech.banao("a", "b")[0], [])
                return
            out, into = put(tmp, "out.png", pichkari(ground(), 300)), put(tmp, "in.png", pichkari(ground(), 430, 510))
            for a, b, way in ((out, into, 1), (into, out, -1)):
                frames, note = beech.banao(a, b)
                self.assertEqual((len(frames), note.get("sarak")), (beech.KITNE, 1))
                plate, mouth = [], []
                for f in frames:
                    plate.append(int(np.where(f[320].astype(int).sum(1) < 330)[0].min()))
                    row = f[322].astype(int)
                    mouth.append(int(np.where((row.sum(1) < 330) & (np.arange(beech.W) > plate[-1] + 40))[0].min()))
                    between = f[290, plate[-1] + 34:mouth[-1] - 4].astype(int)
                    self.assertTrue((abs(between - (150, 150, 160)).max(1) < 14).all(), between)            # one straight rod between the plate and the mouth, in every frame
                    self.assertTrue((f[270, plate[-1] + 34:mouth[-1] - 6].astype(int).sum(1) > 560).all())      # and nothing beside it
                steps = [(y - x) * way for x, y in zip(plate, plate[1:])]
                self.assertTrue(all(0 <= s < 14 for s in steps) and sum(steps) > 110, plate)
                self.assertTrue(508 <= min(mouth) and max(mouth) <= 522, mouth)
            self.assertNotIn("sarak", beech.banao(put(tmp, "c.png", bar(ground(), 120)), put(tmp, "d.png", bar(ground(), 220)))[1])      # a bar that goes as a whole goes into nothing
            self.assertNotIn("sarak", beech.banao(put(tmp, "e.png", ball(ground(), 120, 120)), put(tmp, "f.png", ball(ground(), 170, 66)))[1])

    def test_the_pot_stands_while_the_leaf_comes_to_hang_over_its_edge(self):
        """A pot bent with the leaves that came down over it (11.10.4 b, line 26)."""
        with tempfile.TemporaryDirectory() as tmp:
            if cv2 is None:
                self.assertEqual(beech.banao("a", "b")[0], [])
                return
            a, b = (beech._padho(put(tmp, n, gamla(ground(), h))) for n, h in (("a.png", False), ("b.png", True)))
            m = beech.badla(a, b)
            one, two = beech.sharir(a, b, m)
            stands, hangs = beech.khada(a, m, one, two), beech.khada(b, m, two, one)
            self.assertGreater(stands[335:385, 502:526].mean(), .9)           # the side of the pot over which the leaf hangs in the other picture
            self.assertEqual(int(stands[40:180].sum()), 0)                    # nothing of the leaves that stand
            self.assertLess(hangs[300:390, 485:515].mean(), .05)              # nor of the one that hangs
            early = beech.pal(a, b, beech._naapo(a, b, []))(.2)
            self.assertTrue((abs(early[340:390, 536].astype(int) - (40, 80, 170)).max(1) < 30).all())       # it has not bent with them

    def test_what_cannot_be_laid_on_the_other_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            if cv2 is None:
                self.assertIsNone(beech.ho_sakta("a", "b"))
                return
            a, b = put(tmp, "a.png", bush(ground(), True)), put(tmp, "b.png", bush(ground(), False))
            self.assertFalse(beech.ho_sakta(a, b))
            self.assertEqual(beech.banao(a, b)[0], [])
            short, note = beech.banao(a, b, ghul=True)                       # ... unless it is the last little of a way that went by pictures half-way: that melts, and is soon over
            self.assertEqual((len(short), note["how"]), (beech.GHUL_KE, "ghul"))
            self.assertLess(beech.GHUL_KE * 4, beech.KITNE)

    def test_without_opencv_the_film_goes_on_as_before(self):
        with mock.patch.dict(sys.modules, {"cv2": None}):
            self.assertEqual((beech.banao("a", "b")[0], beech.ho_sakta("a", "b"), beech.phoolo("a", "b")), ([], None, []))


if __name__ == "__main__":
    unittest.main()
