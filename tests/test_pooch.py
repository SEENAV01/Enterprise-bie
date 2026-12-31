"""Touch a thing, choose a question, and the world answers by doing it (bie/brain/pooch.py, 31 December 2026). A post office and a light meter of our own; no line of any book."""
import base64
import re
import sys
import tempfile
import unittest
from io import BytesIO
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import ghatna_film as gf  # noqa: E402
from bie.brain import ghatna_khel as gk  # noqa: E402
from bie.brain import kitab_panna as kp  # noqa: E402
from bie.brain import pooch  # noqa: E402
from bie.brain.saancha import ghatna  # noqa: E402
from tests.test_ghatna_kahani import LINES, NAKSHA, PARCHI  # noqa: E402

DAAK = {"schema": "bie.dhaara-parchi/1", "point": "d1", "naam": "Chitthi ka safar", "drishya": "a small post office", "cheez": {"chitthi": {"nishan": "", "rang": "#fff", "ling": "f", "bahut": "chitthiyan"}},
        "jagah": {"mez": {"naam": "Mez", "kahan": "Mez", "hai": {"chitthi": 9}}, "dabba": {"naam": "Laal dabba", "kahan": "Dabba", "hai": {"chitthi": 0}, "seat": {"chitthi": 3}}, "kamra": {"naam": "Chhantai ka kamra", "kahan": "Kamra", "hai": {"chitthi": 0}, "seat": {"chitthi": 3}}, "ghar": {"naam": "Ghar", "kahan": "Ghar", "hai": {"chitthi": 0}}, "raddi": {"naam": "Tokri", "kahan": "Tokri", "hai": {"chitthi": 0}}},
        "hisse": [{"naam": "Haath", "kahan": "Haath", "leta": {"chitthi@mez": 1}, "deta": {"chitthi@dabba": 1}, "srot": "x"}, {"naam": "Daak ka thaila", "kahan": "Thaila", "leta": {"chitthi@dabba": 1}, "deta": {"chitthi@kamra": 1}, "srot": "x"},
                  {"naam": "Daakiya", "kahan": "Daakiya", "leta": {"chitthi@kamra": 1}, "deta": {"chitthi@ghar": 1}, "srot": "x"}]}


class WhatCanBeAsked(unittest.TestCase):
    def setUp(self):
        self.p = gk.ek_ling(DAAK)
        self.m = ghatna.se_parchi(self.p)
        self.rows = {(r["kis"], r["kism"]): r for r in pooch.sawaal(self.p, self.m)}

    def test_from_whom_to_whom_and_what_for(self):
        self.assertEqual(self.rows["f2", "kahan se"]["q"], "Daak ke thaile ko chitthi kahan se milti hai?")
        self.assertEqual(self.rows["f2", "kahan se"]["a"], "Chitthi Haath se aati hai.")
        self.assertEqual(self.rows["f2", "kahan ko"]["a"], "Chitthi Daakiya ke paas jaati hai.")
        self.assertEqual(self.rows["f2", "kaam"]["a"], "Daak ka thaila chitthi ko Haath se Daakiya tak le jaata hai.")

    def test_a_store_that_nobody_fills_has_no_from(self):
        self.assertNotIn(("f1", "kahan se"), self.rows)
        self.assertNotIn(("f3", "kahan ko"), self.rows)

    def test_no_question_supposes_a_moment(self):
        """Astra's Kaam 32 asked "why did it not arrive?" of what had arrived: here each asks what is always so in this world."""
        for r in self.rows.values():
            self.assertNotRegex(r["q"], r"\b(?:nahi|kyun|abhi|gaya|gayi|pahunch\w*|ruka|ruki)\b")

    def test_who_stops_first_and_for_want_of_what_is_the_diarys(self):
        self.assertEqual(pooch.rukne_par(self.p, self.m, "f1"), ("Daak ke thaile ko chitthi nahi milti, isliye Daak ka thaila ruk jaata hai. Phir ek-ek karke baaki sab bhi rukte hain.", "f2"))
        said, first = pooch.rukne_par(self.p, self.m, "f3")
        self.assertEqual(first, "f2")
        self.assertIn("jagah nahi bachti", said)

    def test_when_nobody_stops_that_is_the_answer_and_no_more_is_claimed(self):
        slip = {**DAAK, "hisse": [*DAAK["hisse"][:2], {**DAAK["hisse"][2], "leta": {"chitthi@dabba": 1}, "deta": {"chitthi@raddi": 1}, "naam": "Safai wala"}], "jagah": {**DAAK["jagah"], "kamra": {"naam": "Chhantai ka kamra", "kahan": "Kamra", "hai": {"chitthi": 0}}}}
        p = gk.ek_ling(slip)
        said, first = pooch.rukne_par(p, ghatna.se_parchi(p), "f3")
        self.assertIsNone(first)
        self.assertTrue(said.startswith("Baaki sab chalta rehta hai"), said)


class OnThePage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.film = gf.banao(PARCHI, LINES)
        cls.d = pooch.banao(PARCHI, NAKSHA, None, cls.film)

    def test_each_question_has_its_stretch_of_a_world(self):
        for r in self.d["sawaal"]:
            film = self.d["duniyaen"][r["duniya"]]["film"]
            self.assertTrue(film["gaanth"][0][0] - .01 <= r["chal"][0] < r["chal"][1] <= film["gaanth"][-1][0] + 1.01, r)      # (what has come stands a moment)
            self.assertTrue(r["q"].endswith("?") and r["a"].endswith("."))
            self.assertTrue(all(0 <= j < len(self.d["sawaal"]) for j in r["aage"]))
        still = [r for r in self.d["sawaal"] if r["kism"] == "na ho"]
        self.assertTrue(still and all(self.d["duniyaen"][r["duniya"]]["tag"].endswith("hua hai") for r in still))
        self.assertTrue(all(r["chal"][1] <= pooch.RUKA + .01 for r in still))

    def test_no_more_than_a_few_stand_before_the_child(self):
        self.assertTrue(all(1 <= len(v) <= pooch.KITNE for k, v in self.d["kis"].items() if k[0] == "f"))
        self.assertEqual(set(self.d["naam"]), set(self.d["kis"]))

    def test_a_finger_asks_the_world_answers_and_the_moment_comes_back(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        from PIL import Image
        plain = BytesIO()
        Image.new("RGB", (160, 90), (120, 140, 130)).save(plain, "PNG")
        baatein = [{"point": "p1", "shart": "", "notes": [{"khaana": "seedhi baat", "kya": "Photocell mein ek plate aur ek collector hai."}], "kyun": [{"n": 4, "baat": "Collector excited electron ko apni taraf le leta hai."}], "galat": []}]
        page = kp.chhune(kp.panna_soch(baatein, kp.drishya_ghatna(self.film), heading="p", sawaal="Khaali jagah kaun bharta hai?"))
        text = kp.page(page, title="p", ghatna={"parchi": PARCHI, "film": self.film, "world": NAKSHA, "tasveer": "data:image/png;base64," + base64.b64encode(plain.getvalue()).decode()})
        self.assertNotIn('"pooch_nahi"', text)
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            (Path(tmp) / "p.html").write_text(text, encoding="utf-8")
            try:
                browser = pw.chromium.launch()
            except Exception as exc:                                  # no browser on this machine
                self.skipTest(str(exc)[:80])
            tab, wrong = browser.new_page(viewport={"width": 1280, "height": 800}), []
            tab.on("pageerror", lambda e: wrong.append(str(e)))
            tab.goto((Path(tmp) / "p.html").as_uri())
            tab.wait_for_function("PANNA.ghatna() && PANNA.ghatna().ho")
            tab.evaluate("PANNA.go(PANNA.seq.findIndex(s => /^g/.test(s.q.drishya || '')), true)")
            tab.wait_for_function("!document.getElementById('poochho').hidden", timeout=5000)
            tab.wait_for_timeout(900)
            was = tab.evaluate("PANNA.ghatna().f")
            # under a finger lies what is drawn there: the middle of a part's body gives that part
            hit = tab.evaluate("""() => { const c = document.querySelector('.cam.on canvas').getBoundingClientRect(), ids = Object.keys(PANNA.pooch.sab.kis).filter(k => k[0] === 'f'); for (let y = 8; y < c.height; y += 12) for (let x = 8; x < c.width; x += 12) { const id = GG.chhua(x, y, PANNA.ghatna().f, ids); if (id) return [id, c.left + x, c.top + y]; } return null; }""")
            self.assertIsNotNone(hit)
            tab.mouse.click(hit[1], hit[2])
            self.assertEqual(tab.locator("#pooch h3").inner_text(), self.d["naam"][tab.evaluate("([a, x, y]) => { const c = document.querySelector('.cam.on canvas').getBoundingClientRect(); return GG.chhua(x - c.left, y - c.top, PANNA.ghatna().f, Object.keys(PANNA.pooch.sab.kis)); }", hit)])
            tab.locator("#pooch div button").first.click()
            tab.wait_for_function("PANNA.ghatna().chal", timeout=3000)
            self.assertEqual(tab.locator("#pooch p").count(), 0)      # first it is shown; the words come when it has been seen
            tab.wait_for_function("document.querySelector('#pooch p')", timeout=15000)
            self.assertIn(tab.locator("#pooch p").inner_text(), [r["a"] for r in self.d["sawaal"]])
            n = next(i for i, r in enumerate(self.d["sawaal"]) if r["kism"] == "na ho")
            tab.evaluate(f"PANNA.pooch.jawab({n})")
            tab.wait_for_function("PANNA.ghatna().chal", timeout=3000)
            self.assertFalse(tab.evaluate("document.getElementById('tag').hidden"))
            tab.locator("#pooch .band").click()
            self.assertEqual(tab.evaluate("[PANNA.ghatna().f, document.getElementById('tag').hidden, document.getElementById('pooch').hidden]"), [was, True, True])
            self.assertEqual(wrong, [])
            browser.close()

    def test_a_question_that_waits_for_the_child_is_not_answered_by_a_touch(self):
        page = (ROOT / "bie/brain/kitab_panna.html").read_text(encoding="utf-8")
        self.assertRegex(page, r"khulaSawaal=\(\)=>\{.*?querySelector\('\.chun'\);return !!c&&!c\.querySelector\('\.sahi'\)")
        for f in ("poochShuru", "poochNaam"):
            self.assertRegex(page, rf"function {f}\([a-z]*\)\{{if\(khulaSawaal\(\)\)return;")


if __name__ == "__main__":
    unittest.main()
