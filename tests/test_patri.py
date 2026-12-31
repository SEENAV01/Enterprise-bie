"""A thing on a way that goes up and down (bie/brain/patri.py): it runs by energy on the way that the picture has. The picture is drawn here by code; no book's picture stands here."""
import math
import unittest
from pathlib import Path

from bie.brain import patri


def oonchai(x):
    """Our own hill road, in percent: a first peak at 25, a dip at 50, a second, higher peak at 78."""
    return 80 - 34 * math.exp(-((x - 25) / 8.5) ** 2) - 58 * math.exp(-((x - 78) / 9.0) ** 2)


def tasveer(size=(1600, 900)):
    from PIL import Image, ImageDraw
    im = Image.new("RGB", size, (206, 206, 210))
    d = ImageDraw.Draw(im)
    pts = [(x / 4 / 100 * size[0], oonchai(x / 4) / 100 * size[1]) for x in range(20, 391)]
    for off, colour in ((-5, (246, 246, 248)), (0, (120, 124, 130)), (5, (246, 246, 248))):
        d.line([(x, y + off) for x, y in pts], fill=colour, width=4)
    for x in range(12, 96, 6):                       # posts, that the way must not run down
        d.line([(x / 100 * size[0], oonchai(x) / 100 * size[1] + 8), (x / 100 * size[0], 0.88 * size[1])], fill=(250, 250, 250), width=8)
    return im


def world(off=1.1):
    """The map as eyes give it: a little beside the truth."""
    q = lambda x: [x + off * 0.6, round(oonchai(x) + off, 1)]
    return {"at": {"Pehli choti": q(25), "Pehli utaar": [q(x) for x in (29, 34, 39, 44)], "Motor chain": [q(x) for x in (59, 63, 67, 71, 74)], "Doosri choti": q(78), "Doosri utaar": [q(x) for x in (82, 86, 90)], "Gaadi": [50, oonchai(50) - 3],
                   "Oonchai khamba": [5, 40]}, "parts": [{"id": "gaadi_1", "name": "Gaadi", "box": [46.5, oonchai(50) - 7, 53.5, oonchai(50)]}, {"id": "chain", "name": "Motor chain", "box": [57, 20, 76, 80]}], "picture": "p"}


LINES = ["Gaadi pehli choti se utar kar neeche aa rahi hai.", "Doosri motor band ho, toh woh doosri chadhai par thoda chadh kar wapas laut aati hai.",
         "Ab motor chalu karo: chain gaadi ko kheench kar doosri, aur bhi oonchi choti tak le jaati hai."]


class TheWay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.form = patri.taiyaar(patri.pehchano(world(), LINES), tasveer())
        cls.raah = patri.Raah(cls.form["raah"])

    def test_it_is_found_in_the_picture_and_not_only_on_the_map(self):
        far = [abs(y - oonchai(x)) for x, y in self.form["raah"] if 27 < x < 45 or 57 < x < 76]
        near_x = [min(math.hypot(x - u / 5, (y - oonchai(u / 5)) * patri.H) for u in range(100, 460)) for x, y in self.form["raah"] if 27 < x < 88]
        self.assertLess(sum(near_x) / len(near_x), 0.45)                          # the map stood 0.9 beside it
        self.assertLess(max(near_x), 1.1)
        self.assertTrue(far)

    def test_its_peaks_and_where_the_thing_stands(self):
        self.assertEqual(len(self.raah.chotiyan), 1 if self.form["raah"][0][0] > 24 else 2)
        x, _ = self.raah.at(self.form["ghar"])
        self.assertAlmostEqual(x * 100, 50, delta=1.5)
        self.assertGreater(self.form["choti2"], self.form["chain"][0])

    def test_no_picture_leaves_the_maps_own_line(self):
        form = patri.taiyaar(patri.pehchano(world(), LINES), None)
        self.assertGreater(len(form["raah"]), 50)

    def test_what_is_no_such_world_is_left_alone(self):
        w = world()
        self.assertIsNone(patri.pehchano({**w, "at": {k: v for k, v in w["at"].items() if k != "Motor chain"}}, LINES))
        self.assertIsNone(patri.pehchano({**w, "parts": w["parts"][1:]}, LINES))
        self.assertIsNone(patri.pehchano(w, ["Yeh ek khet hai."]))


class TheRun(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        w = world()
        w["at"]["Shuru"], w["at"]["Chadhai"] = [8.6, oonchai(8)], [[x, oonchai(x)] for x in (12, 16, 19, 22)]
        cls.form = patri.taiyaar(patri.pehchano(w, LINES), tasveer())
        cls.out = patri.for_player(cls.form, [{"text": x, "dur": 0.307 * len(x.split()) + 1.44, "after": 0.45} for x in LINES])
        cls.raah = patri.Raah(cls.form["raah"])

    def test_let_go_it_comes_no_higher_than_it_was(self):
        """The law of energy: what is let go at a height does not climb above it by itself."""
        s0 = self.raah.L[self.raah.chotiyan[0]] + 0.01
        for g in (0.12, 0.4, 1.0):
            run = patri.daud(self.raah, s0, 12.0, g=g)
            high = min(self.raah.at(s)[1] for _, s, _ in run)
            self.assertGreaterEqual(high, self.raah.at(s0)[1] - 0.004, g)
            self.assertGreater(max(s for _, s, _ in run), self.form["ghar"] + 0.05)      # and yet it does climb the next hill

    def test_off_it_comes_back_on_it_comes_up(self):
        self.assertEqual(patri.jaanch(self.out), [])
        self.assertEqual([k[2] for k in self.out["likha"]], ["band", "chalu"])
        band, chalu = self.out["likha"]
        free = [(t, s) for t, s in self.out["rows"] if band[0] <= t <= band[1]]
        most = max(free, key=lambda r: r[1])
        self.assertGreater(most[1], self.form["ghar"] + 0.05)
        self.assertLess(most[1], self.form["choti2"] - 0.05)
        self.assertLess(abs(free[-1][1] - self.form["ghar"]), 0.08)               # it has come back into the dip
        self.assertAlmostEqual(self.out["rows"][-1][1], self.form["choti2"], delta=0.01)
        long = [0.307 * len(x.split()) + 1.44 for x in LINES]
        word = long[0] + 0.45 + long[1] * LINES[1].lower().find("thoda") / len(LINES[1])
        self.assertAlmostEqual(most[0], word, delta=1.0)                          # it turns on the word that says so

    def test_a_run_told_by_two_lines_is_one_run(self):
        """"It has come down from the first peak" is a line of its own: it is down when that is said, and climbs only when the next line has told that the motor is off."""
        lines = ["Ise ek prayog se dekho: gaadi pehli choti se utar kar doosri pahadi ke paas aayi hai.", "Agar doosri motor band ho, toh gaadi is oonchi pahadi par thoda chadh kar wapas laut aati hai.", LINES[2]]
        dur = [0.078 * len(x) for x in lines]
        for form in (self.form, patri.taiyaar(patri.pehchano(world(), lines), tasveer())):      # and where the way begins on the first peak
            out = patri.for_player(form, [{"text": x, "dur": d, "after": 0.45} for x, d in zip(lines, dur)])
            self.assertEqual(patri.jaanch(out), [])
            at = lambda t: next(s for (a, s), b in zip(out["rows"], out["rows"][1:] + [[1e9, 0]]) if a <= t < b[0])
            utar = dur[0] * lines[0].find("utar") / len(lines[0])
            self.assertAlmostEqual(at(utar - 0.3), at(0.0), delta=0.004)          # it stands on the peak till its word
            self.assertAlmostEqual(at(dur[0] + 0.05), form["ghar"], delta=0.02)
            band = dur[0] + 0.45 + dur[1] * lines[1].find("band") / len(lines[1])
            self.assertLess(at(band) - form["ghar"], 0.06)
            thoda = dur[0] + 0.45 + dur[1] * lines[1].find("thoda") / len(lines[1])
            free = [(t, s) for t, s in out["rows"] if t < dur[0] + 0.45 + dur[1]]
            most = max(free, key=lambda r: r[1])
            self.assertAlmostEqual(most[0], thoda, delta=0.35)
            self.assertGreater(most[1], form["ghar"] + 0.05)
            self.assertLess(abs(free[-1][1] - form["ghar"]), 0.08)

    def test_a_leap_and_a_car_that_floats_over_the_peak_are_caught(self):
        rows = [list(r) for r in self.out["rows"]]
        rows[40][1] += 0.4
        self.assertTrue(any("leaps" in x for x in patri.jaanch({**self.out, "rows": rows})))
        band = self.out["likha"][0]
        over = [[t, self.form["choti2"] if band[0] < t < band[1] else s] for t, s in self.out["rows"]]
        self.assertTrue(any("gets over the higher peak" in x for x in patri.jaanch({**self.out, "rows": over})))

    def test_one_line_of_the_pull_alone(self):
        """As film V1's script had it: only that the second chain takes it higher."""
        got = patri.for_player(self.form, [{"text": "Yahi doosri chain hai, jo gaadi ko aur bhi oonchi choti tak le jaati hai.", "dur": 6.0}])
        self.assertEqual([k[2] for k in got["likha"]], ["chalu"])
        self.assertAlmostEqual(got["rows"][-1][1], self.form["choti2"], delta=0.01)


class AMapThatNamesNoChain(unittest.TestCase):
    """Job bi6-g (31 December 2026): BIE's own picture had the car on the first peak, its map the whole way in 22 points from peak to peak, and the chain by no name. The car was slid from place to place, through the air."""
    LINES = ["Ise ek prayog se dekho: gaadi pehli choti se utar kar doosri pahadi ke paas aayi hai.", "Agar doosri motor band ho, toh gaadi is oonchi pahadi par thoda chadh kar wapas laut aati hai.", LINES[2]]

    def world(self, gaadi=29):
        q = lambda x: [x, round(oonchai(x), 1)]
        return {"picture": "p", "at": {"Patri": [q(x) for x in range(25, 79, 2)] + [q(78)], "Pehli choti": q(25), "Doosri choti": q(78), "Ghaati": q(50), "Doosri motor": [58, 84], "Gaadi": [gaadi, oonchai(gaadi) - 4]},
                "parts": [{"id": "gaadi_1", "name": "Gaadi", "box": [gaadi - 3, oonchai(gaadi) - 7, gaadi + 3, oonchai(gaadi)]}]}

    def test_the_climb_to_the_higher_peak_is_what_is_pulled(self):
        form = patri.taiyaar(patri.pehchano(self.world(), self.LINES), tasveer())
        raah = patri.Raah(form["raah"])
        self.assertAlmostEqual(raah.at(form["chain"][0])[0] * 100, 50, delta=4)
        self.assertAlmostEqual(raah.at(form["chain"][1])[0] * 100, 78, delta=2)
        self.assertLess(form["ghar"], form["neeche"] - 0.1)                       # it stands up there in the picture, and comes to stand in the dip
        self.assertIsNone(patri.pehchano(self.world(), ["Gaadi choti par khadi hai."]))      # nobody speaks of a pull

    def test_it_is_let_go_climbs_a_little_comes_back_and_is_pulled_up(self):
        form = patri.taiyaar(patri.pehchano(self.world(), self.LINES), tasveer())
        out = patri.for_player(form, [{"text": x, "dur": 0.078 * len(x), "after": 0.45} for x in self.LINES])
        self.assertEqual((patri.jaanch(out), [k[2] for k in out["likha"]]), ([], ["band", "chalu"]))
        raah, (a, b, _) = patri.Raah(form["raah"]), out["likha"][0]
        self.assertAlmostEqual(out["rows"][0][1], form["ghar"], delta=0.02)
        free = [(t, s) for t, s in out["rows"] if a <= t <= b]
        most = max(free, key=lambda r: r[1])
        self.assertGreater(most[1], form["neeche"] + 0.05)
        self.assertGreater(raah.at(most[1])[1], raah.at(form["ghar"])[1] - 0.004)      # no higher than it was let go from
        self.assertLess(abs(free[-1][1] - form["neeche"]), 0.09)
        self.assertAlmostEqual(out["rows"][-1][1], form["choti2"], delta=0.01)

    def test_one_that_stands_low_stays_where_it_is(self):
        form = patri.taiyaar(patri.pehchano(self.world(50), self.LINES), tasveer())
        self.assertEqual(form["neeche"], form["ghar"])


class TheShot(unittest.TestCase):
    def test_what_the_maker_had_it_do_is_left_out(self):
        film = {"shots": [{"id": "S1", "place": "Mele ka jhoola", "dive": {"x": 1}, "visual": {"type": "cutaway", "parts": [{"id": "gaadi_1"}, {"id": "chain"}]},
                           "sentences": [{"roman": x, "acts": [{"part": "chain", "do": "push"}], "names": [{"on": "x"}], "pins": [{"label": "doosri choti = uska ghar", "x": 78, "y": oonchai(78) - 4}], "zoom": {"x": 60, "y": 50, "scale": 1.4}} for x in LINES]},
                          {"id": "S2", "place": "Kahin aur", "sentences": [{"roman": "x", "acts": [1]}]}]}
        got = patri.apply(film, {"worlds": {"Mele ka jhoola": world()}}, lambda w: None)
        self.assertEqual(got, ["S1"])
        s = film["shots"][0]
        self.assertEqual((s["patri"]["mel"], s["sentences"][0]["pins"]), ("doosri choti = uska ghar", []))      # what the peak stands for is said when it is up there
        self.assertEqual([p["id"] for p in s["visual"]["parts"]], ["gaadi_1"])
        self.assertEqual((s["sentences"][0]["acts"], s["sentences"][0]["zoom"]["scale"], s["whole"]), ([], 1.0, True))
        self.assertEqual(film["shots"][1]["sentences"][0]["acts"], [1])
        from bie.brain import studio_film
        need = studio_film.part_requests(s, {"gaadi_1": {"box": [46, 60, 54, 72]}})
        self.assertEqual([(r["id"], r["moves"]) for r in need], [("gaadi_1", True)])      # it is cut, though no line acts on it, and the picture is cleaned under it (the dry run of job bi6-f: nothing was cut, and the car stood still)

    def test_the_first_peak_bears_its_name_when_it_is_said(self):
        """Job bi6-h, line 15: "the car came down from the first peak" stood still for seven seconds, and nothing said which peak was the first."""
        film = {"shots": [{"id": "S1", "place": "Jhoola", "visual": {}, "sentences": [{"roman": x} for x in LINES]}]}
        patri.apply(film, {"worlds": {"Jhoola": world()}}, lambda w: None)
        form = film["shots"][0]["patri"]
        (name, x, y), = form["naam"]
        self.assertEqual(name, "Pehli choti")
        self.assertLess(math.hypot(x - 25, (y - oonchai(25)) * patri.H), 2.5)
        got = patri.for_player(form, [{"text": t, "dur": 6.0} for t in LINES])
        (n, _, _, a, b), = got["naam"]
        self.assertTrue(n == name and 0 < a < 3 and b < 6.6)                              # with its word, and gone with its line: the second peak then has what it stands for
        self.assertEqual(patri.for_player({**form, "naam": []}, [{"text": t, "dur": 6.0} for t in LINES])["naam"], [])

    def test_the_picture_that_is_moved_up_is_as_high_as_it_was(self):
        """It was given 5.5 % more height with the move, so its picture was cut at the sides to fill it and the car, placed in percent, hung over the rail."""
        from bie.brain import studio_film
        page = Path(studio_film.__file__).parent / "studio_player.html"
        build = page.read_text(encoding="utf-8").split("function patriBuild(s){")[1].split("function patriLine")[0]
        self.assertIn("style.top='-5.5%';$('world').style.bottom='5.5%'", build)
        self.assertIn("style.top=$('world').style.bottom=''", build)                       # and stands as before for the next picture


if __name__ == "__main__":
    unittest.main()
