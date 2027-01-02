"""The round glass in which molecules are seen (bie/brain/anu_sheesha.py; NIYAM TG-268, 2 January 2027)."""
from __future__ import annotations

import base64
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import film_build  # noqa: E402
from bie.brain import anu_sheesha, parda_bhasha  # noqa: E402

try:
    import numpy as np
except ImportError:
    np = None


def padho(got):
    return np.frombuffer(base64.b64decode(got["jagah"]), "<u2").reshape(-1, got["n"], 2) / 65535 * 2.4 - 1.2


class InTheGlass(unittest.TestCase):
    def setUp(self):
        if np is not None:
            self.did = {n: anu_sheesha.chalao(n, c, 6, 1.0, 5.0) for n, c in (("pighalna", "Barf"), ("ghulna", "Cheeni"), ("zang", "Lohe ki chhad"), ("jamna", "Paani"), ("crystal", "Namak"))}

    def test_as_many_at_every_moment_and_all_of_them_within_it(self):
        if np is None:
            return self.assertIsNone(anu_sheesha.chalao("pighalna", "Barf", 6, 1, 5))
        for naam, got in self.did.items():
            way = padho(got)
            self.assertEqual(len(got["roop"]), got["n"], naam)
            self.assertGreaterEqual(len(way), 6 * anu_sheesha.FPS, naam)
            self.assertLess(np.hypot(way[..., 0], way[..., 1]).max(), 1.12, naam)
            self.assertLess(np.abs(np.diff(way, axis=0)).max(), .45, naam)      # none leaps
            self.assertLess(len(json.dumps(got)), 120_000, naam)

    def test_what_is_bound_trembles_in_its_place_until_its_time(self):
        if np is None:
            return self.assertIsNone(anu_sheesha.chalao("pighalna", "Barf", 6, 1, 5))
        got = self.did["pighalna"]
        way, late = padho(got), int(np.argmax(got["chhoot"]))
        t = int((got["chhoot"][late] - .1) * got["fps"])
        self.assertLess(np.hypot(*(way[:t, late] - way[0, late]).T).max(), .09)
        self.assertGreater(way[-1][:, 1].mean(), way[0][:, 1].mean() + .25)     # and has run down in the end
        early, hot = (np.hypot(*(way[a:b, late] - way[:t, late].mean(0)).T).mean() for a, b in ((0, 12), (t - 12, t)))
        self.assertGreater(hot, 1.5 * early)                                    # it trembles the more the warmer it is

    def test_the_sugar_goes_all_over_the_water_and_takes_water_with_it(self):
        if np is None:
            return self.assertIsNone(anu_sheesha.chalao("ghulna", "Cheeni", 6, 1, 5))
        got = self.did["ghulna"]
        way, sugar = padho(got), np.array([k == "cheeni" for k in got["roop"]])
        near = lambda f: np.mean([np.sort(np.hypot(*(f[sugar] - p).T))[1] for p in f[sugar]])
        self.assertGreater(near(way[-1]), near(way[0]) * 1.05)
        self.assertLess(way[0][sugar][:, 0].max(), .05)
        self.assertGreater(way[-1][sugar][:, 0].max(), .4)
        with_water = [int((np.hypot(*(way[-1][~sugar] - p).T) < .27).sum()) for p in way[-1][sugar]]
        self.assertGreater(np.median(with_water), 2)

    def test_iron_becomes_rust_where_oxygen_has_come(self):
        if np is None:
            return self.assertIsNone(anu_sheesha.chalao("zang", "Loha", 6, 1, 5))
        got = self.did["zang"]
        way = padho(got)
        self.assertTrue(got["badal"])
        oxygen = np.array([k == "O" for k in got["roop"]])
        for i, t, kind in got["badal"]:
            self.assertEqual((got["roop"][i], kind), ("Fe", "zang"))
            f = way[min(len(way) - 1, int((t + .1) * got["fps"]))]
            self.assertLess(np.hypot(*(f[oxygen] - f[i]).T).min(), .2)

    def test_what_becomes_solid_is_the_same_run_backwards(self):
        if np is None:
            return self.assertIsNone(anu_sheesha.chalao("jamna", "Paani", 6, 1, 5))
        one, two = anu_sheesha.chalao("pighalna", "Barf", 6, 1, 5), self.did["jamna"]
        self.assertEqual(one["n"], two["n"])
        self.assertTrue(two["ulta"])
        self.assertLess(np.abs(padho(one)[::-1] - padho(two)).max(), 1e-3)
        self.assertEqual({k["k"] for k in self.did["crystal"]["kunji"]}, {"Na", "Cl", "H2O"})

    def test_no_glass_where_nothing_is_bound(self):
        for naam in ("ubalna", "jalna", "sokhna", "katna", ""):
            self.assertIsNone(anu_sheesha.chalao(naam, "Paani", 6, 1, 5))

    def test_it_stands_beside_the_thing_and_its_names_are_read_in_the_other_script(self):
        if np is None:
            return self.assertIsNone(anu_sheesha.chalao("ghulna", "Cheeni", 6, 1, 5))
        box = lambda a, b, c, d: [[a, b], [c, b], [c, d], [a, d]]
        for thing, side in ((box(30, 40, 50, 80), 1), (box(55, 40, 75, 80), -1), (box(5, 52, 95, 70), 0)):
            h = {"parivaar": "ghulna", "par": "Cheeni", "T": 5, "a": {"kabhi": [[1, thing], [5, thing]]}, "b": {"poly": thing}}
            film_build.sheesha_lagao(h, 1.0, 6.0, thing)
            g = h["sheesha"]
            self.assertTrue(g["x"] - g["r"] >= 0 and g["x"] + g["r"] <= 100 and g["y"] - 1.78 * g["r"] >= 0)
            if side:
                self.assertEqual(g["x"] > 50, side > 0)
            else:
                self.assertLess(g["y"] + 1.78 * g["r"], 52)                 # over what goes all across
                self.assertIn("bagal", g)
        data = {"shots": [{"sentences": [{"hote": [h]}]}]}
        self.assertIn("cheeni ka molecule", [x[k] for x, k in parda_bhasha.jagahen(data)])

    def test_the_page_finds_each_where_it_was_worked_out(self):
        if np is None or not shutil.which("node"):
            return self.assertIsNone(anu_sheesha.chalao("", "x", 6, 1, 5))
        page = (ROOT / "bie/brain/studio_player.html").read_text(encoding="utf-8")
        js = page[page.index("function sheeshaGo("):page.index("function hSheesha(")]
        got = self.did["pighalna"]
        run = f"const h={{d:{{sheesha:{json.dumps(got)}}}}};{js};sheeshaGo(h);console.log(JSON.stringify([anuAt(h,5,2),anuAt(h,5,99),h.pal]))"
        there, last, n = json.loads(subprocess.run(["node", "-e", run], capture_output=True, text=True, check=True).stdout)
        way = padho(got)
        self.assertEqual(n, len(way))
        self.assertLess(np.abs(np.array(there) - way[2 * got["fps"], 5]).max(), 1e-3)
        self.assertLess(np.abs(np.array(last) - way[-1, 5]).max(), .05)


if __name__ == "__main__":
    unittest.main()
