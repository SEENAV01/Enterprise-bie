"""Change one thing, guess, run both worlds, then why (bie/brain/jaal_khel.py). The forms here are the tests' own small ones."""
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

from bie.brain import jaal_khel as jk
from bie.brain import vastu
from bie.brain.saancha import jaal


def form():
    return {"schema": jk.SCHEMA, "naam": "Rassi", "pehle": "Dekho.",
            "model": {"schema": jaal.SCHEMA, "kahan_se": "baayein sire se", "T": 0.0118, "bhaar": 0.005, "hisse": [{"id": "t", "tak": 0.72, "tanaav": 60}],
                      "sire": [{"kya": "dhakka", "kitna": 0.012, "der": 0.0024}, {"kya": "bandha"}], "nishaan": {"yahan": 0.36}},
            "dikhao": {"roop": "dori", "naam": "Rassi", "kahan": {"se": [15, 50], "tak": [90, 50]}, "nishaan": {"yahan": {"naam": "Yeh tukda"}}, "kadam": [{"tak": 0.0118, "der": 8}]},
            "sawaal": [{"badlo": {"hisse.0.tanaav": 240}, "kya": "Rassi kas di", "poochho": "Lehar kaisi jaayegi?", "puch": {"kya": "raftaar", "se": 0.05, "tak": 0.2},
                        "vikalp": {"kam": "Dheemi", "wahi": "Utni hi tez", "zyada": "Zyada tez"}, "wajah": "Padosi zyada zor se kheenchta hai.", "galat": {"kam": "Sakht hona dheema hona nahi.", "wahi": "Khinchaav badla."}},
                       {"badlo": {"sire.0.kitna": 0.0165}, "kya": "Haath ne ooncha jhatka diya", "poochho": "Lehar kaisi jaayegi?", "puch": {"kya": "raftaar", "se": 0.05, "tak": 0.4},
                        "vikalp": {"kam": "Dheemi", "wahi": "Utni hi tez", "zyada": "Zyada tez"}, "wajah": "Speed haath se nahi banti.", "galat": {"kam": "Dono saath pahunchi.", "zyada": "Dono saath pahunchi, dekho."}},
                       {"badlo": {"sire.1": {"kya": "khula"}}, "kya": "Doosra sira khol diya", "poochho": "Lehar wapas kaisi aayegi?", "puch": {"kya": "sabse", "kahan": "yahan", "t_se": 0.0085},
                        "vikalp": {"wahi": "Ulti, jaise pehle", "ulta": "Seedhi, jaisi gayi", "kam": "Aayegi hi nahi"}, "wajah": "Khula sira khud upar uthta hai.", "galat": {"wahi": "Ab sira hil sakta hai.", "kam": "Energy kahin jaati nahi."}}]}


def crest(run, naam, u):
    """Where the line called ``naam`` is highest at a screen second, across the picture."""
    x = next(t for t in run if t["naam"] == naam)
    card = vastu.cards()[x["card"]]
    pieces = vastu.draw(card, dict(vastu.defaults(card), **dict(x["maan"], u=u)), {k: vastu.taar(v) for k, v in x["taar"].items()})
    at = [p["at"] for p in pieces if p["kind"] == "curve"][1]
    return min(zip(at[1::2], at[::2]))[1], 28.125 - min(at[1::2])


class TheGame(unittest.TestCase):
    def test_the_right_answer_is_the_runs_own_and_is_seen_on_the_screen(self):
        f = form()
        self.assertEqual(jk.problems(f), [])
        got = jk.banao(f)
        self.assertEqual([k.get("sahi") for k in got["kadam"]], [None, "zyada", "wahi", "ulta"])
        self.assertEqual(got["U"], 8)
        tight, high = got["runs"]["q1"], got["runs"]["q2"]
        self.assertGreater(crest(tight, "Rassi", 7.5)[0] - crest(tight, "Pehle", 7.5)[0], 15)
        self.assertAlmostEqual(crest(high, "Rassi", 7.5)[0], crest(high, "Pehle", 7.5)[0], delta=1)
        self.assertGreater(crest(high, "Rassi", 7.5)[1], 1.3 * crest(high, "Pehle", 7.5)[1])        # one scale for both worlds
        self.assertGreater(crest(tight, "Rassi", 7.9)[0], 70)                                        # it stops as the faster one gets there

    def test_what_is_not_fit_for_a_child_is_refused_with_the_reason(self):
        for spoil, word in ((lambda f: f["sawaal"][0]["galat"].pop("kam"), "no reason"), (lambda f: f["sawaal"][0]["vikalp"].pop("zyada"), "not among the choices"), (lambda f: f["sawaal"][0].pop("wajah"), "missing"),
                            (lambda f: f["sawaal"][0].update(kya="Rassi kas di, ab zyada"), "say the answer"), (lambda f: f["sawaal"][0]["badlo"].update({"hisse.0.tanaav": 63}), "apart"),
                            (lambda f: f["sawaal"][0].update(badlo={"hisse.3.tanaav": 1}), "not in the model"), (lambda f: f["dikhao"].update(roop="paani"), "not yet"), (lambda f: f["model"].pop("T"), "T:"),
                            (lambda f: f.update(sawaal=[]), "at least one"), (lambda f: f["dikhao"]["kadam"].append({"tak": 1}), "one step")):
            bad = deepcopy(form())
            spoil(bad)
            found = jk.problems(bad)
            self.assertTrue(any(word in x for x in found), (word, found))
            with self.assertRaises(jk.KhelError):
                jk.banao(bad)

    def test_the_page_says_nothing_before_the_child_has_seen(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            out = Path(tmp, "khel.html")
            jk.page([jk.banao(form())], {}, out)
            try:
                browser = pw.chromium.launch()
            except Exception as exc:                                                    # no browser on this machine
                self.skipTest(str(exc)[:80])
            tab, errors = browser.new_page(viewport={"width": 1280, "height": 800}), []
            tab.on("pageerror", lambda e: errors.append(str(e)))
            tab.goto(out.as_uri())
            tab.evaluate("window.TEZ=12")
            tab.click("#chalao")
            tab.wait_for_function("!KHEL.state().playing")
            tab.click("#aage")
            self.assertTrue(tab.is_disabled("#chalao"))                                  # first a guess
            tab.click('#chunav button[data-id="kam"]')
            said = tab.inner_text("body")
            self.assertNotIn("Padosi zyada zor", said)
            self.assertNotIn("Sakht hona", said)
            tab.click("#chalao")
            tab.wait_for_function("KHEL.state().phase==='khula'")
            said = tab.inner_text("#bol")
            self.assertIn("Sakht hona dheema hona nahi.", said)
            self.assertIn("Padosi zyada zor", said)
            self.assertEqual(tab.evaluate("KHEL.log"), [{"sawaal": "q1", "chuna": "kam", "sahi": False}])

            def ask(choice):
                tab.click(f'#chunav button[data-id="{choice}"]')
                tab.click("#chalao")
                tab.wait_for_function("KHEL.state().phase==='khula'")
            order = "[...document.querySelectorAll('#chunav button')].map(b => b.dataset.id).join()"
            was = tab.evaluate(order)
            self.assertEqual(tab.evaluate("KHEL.steps.map(s => s.ho)"), [True, False, False, False])      # a wrong answer leaves its ask open
            tab.click("#aage")
            ask("wahi")
            tab.click("#aage")
            ask("ulta")
            self.assertEqual((tab.inner_text("#aage"), tab.is_visible("#dobara")), ("Phir koshish karo", False))      # it comes back after the others
            tab.click("#aage")
            self.assertEqual(tab.evaluate("KHEL.state().at"), 1)
            self.assertNotEqual(tab.evaluate(order), was)
            ask("zyada")
            self.assertEqual((tab.evaluate("KHEL.steps.every(s => s.ho)"), tab.is_visible("#aage"), tab.is_visible("#dobara")), (True, False, True))
            self.assertEqual(errors, [])
            browser.close()


if __name__ == "__main__":
    unittest.main()
