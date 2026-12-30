"""A wrong thought, run (bie/brain/galat_duniya.py): the world in which it is so, and the true one from the same place by the same clock. The slip is our own light meter of test_ghatna_kahani, of no book."""
import base64
import tempfile
import unittest
from copy import deepcopy
from io import BytesIO
from pathlib import Path

from PIL import Image

from bie.brain import dhaara_parchi as dp
from bie.brain import galat_duniya as gd
from bie.brain import ghatna_film as gf
from bie.brain import kitab_panna as kp
from tests.test_ghatna_kahani import LINES, NAKSHA, PARCHI

SLIP = {**deepcopy(PARCHI), "galat": [{"n": 9, "band": "Harkara"}]}


class TwoWorldsFromOnePlace(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.told = gf.banao(SLIP, LINES)
        cls.two = gd.duniya(SLIP, "Harkara", NAKSHA, None, cls.told)

    def plate(self, kya):
        """What the plate's electron does: "kam" when it has gone, "aam" when the plate is whole again."""
        return [r[1] for r in self.two[kya]["khel"]["kahani"]["haalat"]["patti"]["rows"]]

    def test_the_thought_is_true_in_the_one_and_false_in_the_other(self):
        self.assertEqual(self.plate("jhooth")[-1], "kam")                         # "it gives one electron and is finished"
        self.assertEqual(self.plate("jhooth").count("josh"), 1)
        self.assertGreaterEqual(self.plate("sach").count("josh"), 2)              # it is made whole, and gives again
        self.assertEqual(self.two["jhooth"]["khel"]["kahani"]["haalat"]["jaal"]["rows"][-1][1], "zyada")      # and what it gave stands where it came to: nobody takes it on

    def test_nothing_but_the_one_part_is_other(self):
        a, b = self.two["jhooth"], self.two["sach"]
        self.assertEqual((a["chal"], a["film"]["gaanth"], a["film"]["nazar"]), (b["chal"], b["film"]["gaanth"], b["film"]["nazar"]))
        self.assertLessEqual(a["chal"][1], gd.SHURU + gd.LAMBA)
        for x in (a, b):
            self.assertEqual([lamp["kab"] for lamp in x["khel"]["kahani"]["ujala"].values()], [[[-9.0, None]]])      # the light falls all the while

    def test_a_name_that_the_film_does_not_use_is_not_written(self):
        used = {x for r in self.told["nazar"] for x in r["naam"]}
        self.assertTrue(set(self.two["sach"]["film"]["nazar"][0]["naam"]) <= used)

    def test_the_slip_is_read_with_it_and_what_is_wrong_is_told(self):
        self.assertEqual(dp.dekho(SLIP), [])
        said = lambda rows: gd.dekho({**SLIP, "galat": rows})
        self.assertIn("'Bijli' is no part of this slip", said([{"n": 9, "band": "Bijli"}])[0])
        self.assertIn("said twice", said([{"n": 9, "band": "Harkara"}, {"n": 9, "band": "Ammeter"}])[0])
        self.assertIn("galat: [", said([{"n": "nau", "band": "Harkara"}])[0])
        self.assertEqual(gd.dekho(PARCHI), [])


class InTheNotes(unittest.TestCase):
    BAAT = [{"point": "p1", "notes": [{"khaana": "seedhi baat", "kya": "Collector excited electron ko le leta hai."}], "kyun": [],
             "galat": [{"n": 5, "soch": "Collector neeche hai.", "sach": "Scale par collector upar hai."}, {"n": 9, "soch": "Plate ek electron deti hai aur khatam.", "sach": "Har baar wahi electron laut kar use bharta hai."}]}]

    def html(self, slip):
        plain = BytesIO()
        Image.new("RGB", (160, 90), (120, 140, 130)).save(plain, "PNG")
        film = gf.banao(slip, LINES)
        p = kp.chhune(kp.panna_soch(self.BAAT, kp.drishya_ghatna(film), heading="p"))
        return kp.page(p, title="p", ghatna={"parchi": slip, "film": film, "world": NAKSHA, "tasveer": "data:image/png;base64," + base64.b64encode(plain.getvalue()).decode()})

    def test_the_reader_runs_the_wrong_world_and_then_the_true_one(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            try:
                browser = pw.chromium.launch()
            except Exception as exc:                                              # no browser on this machine
                self.skipTest(str(exc)[:80])
            for slip, many in ((SLIP, 1), (PARCHI, 0)):
                (Path(tmp) / "p.html").write_text(self.html(slip), encoding="utf-8")
                tab, wrong = browser.new_page(viewport={"width": 1280, "height": 800}), []
                tab.on("pageerror", lambda e: wrong.append(str(e)))
                tab.goto((Path(tmp) / "p.html").as_uri())
                tab.wait_for_function("PANNA.ghatna() && PANNA.ghatna().ho")
                self.assertEqual(tab.locator(".do").count(), many)                # only beside the thought that is one part standing still
                if many:
                    for button, words, line in ((".jh", "Agar yeh sach hota", "Plate ek electron deti hai aur khatam."), (".sc", "Asal mein", "Har baar wahi electron laut kar use bharta hai.")):
                        tab.locator(".do " + button).click()
                        self.assertEqual(tab.locator("#tag").inner_text(), words)
                        self.assertEqual(tab.evaluate("PANNA.seq[PANNA.at()].q.text"), line)
                        tab.wait_for_function("PANNA.ghatna().f > 0.5")
                    tab.locator(".t").first.click()                               # and reading on puts it all away
                    self.assertTrue(tab.locator("#tag").is_hidden())
                self.assertEqual(wrong, [])
                tab.close()
            browser.close()


if __name__ == "__main__":
    unittest.main()
