"""The tutor's layer on a film: a touch, a question, an answer that is seen, and on from there (bie/brain/tutor.py, tutor.js; NIYAM TG-224; 1 January 2027). The lesson here is our own: a flour mill."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import studio_film, tutor  # noqa: E402
from tests.test_screen_words import png  # noqa: E402

LINES = ["Yeh gaon ki chakki hai.", "Anaj upar se girta hai.", "Patthar ghoomkar anaj peesta hai.", "Patthar bhaari hota hai, isliye daana tootta hai.", "Aata neeche thaile mein aata hai."]


def film():
    picture = png(64, 36, lambda x, y: (120, 90, 60) if x < 32 else (200, 190, 170))
    shots = [{"id": "S1", "img": picture, "parts": [], "sentences": [{"text": t, "roman": t, "en": t, "dur": 1} for t in LINES]}]
    return {"shots": shots, "kit": studio_film.kit_for(shots), "cheezein": {"roz.patthar": {"names": ["Patthar"], "lines": [3]}, "roz.anaj": {"names": ["Anaj", "Daana"], "lines": [2]}, "roz.thaila": {"names": ["Thaila"], "lines": [5]},
                                                                                "abstract.dabba": {"names": ["Kaam dabba"], "lines": [3]}}}


MAPS = {"worlds": {"Chakki": {"at": {"Patthar": [25, 50], "Anaj": [70, 20]}, "areas": {"Patthar": {"box": [10, 30, 40, 80]}}}}}
DO_JAGAH = {"worlds": {"Chakki": {**MAPS["worlds"]["Chakki"], "at": {"Patthar": [25, 50], "Anaj": [[57, 20], [90, 20]]}}}}      # the grain lies in two places
ROWS = [{"kism": "card", "naam": "seedhi baat", "lines": [{"text": "Chakki peesti hai."}]},
        {"kism": "kyun", "line": 4, "q": "Patthar ke neeche daana tootta kyun hai?", "lines": [{"text": "Patthar ka bojh us par aata hai.", "hisse": ["Patthar"]}],
         "aur": {"q": "Halka patthar kyun nahi chalta?", "lines": [{"text": "Uska bojh daane ki pakad se kam hai."}]}},
        {"kism": "galat", "line": 2, "lagta": "Girti cheez zor se lagti hai.", "lines": [{"text": "Anaj girne se hi pis jaata hai."}, {"text": "Girne se daana sirf uchhalta hai."}]},
        {"kism": "kyun", "line": 5, "q": "", "lines": [{"text": "bina sawaal ka"}]},
        {"kism": "card", "naam": "doubt", "lines": [{"text": "Aata thaile tak khud kaise pahunchta hai?"}, {"text": "Ghoomta patthar use kinaare par dhakelta hai."}]},
        {"kism": "card", "naam": "doubt", "lines": [{"text": "Bijli kahan se aati hai?"}, {"text": "Dooor ke bijlighar se."}]}]
WHERE = {n: "Chakki" for n in range(1, 6)}


class WhatTheLayerKnows(unittest.TestCase):
    def setUp(self):
        self.data = tutor.banao(film(), MAPS, WHERE, json.loads(json.dumps(ROWS)))
        self.of = {c["id"]: c for c in self.data["cheez"]}

    def test_a_thing_has_its_lines_its_questions_and_its_place(self):
        self.assertEqual(set(self.of), {"roz.patthar", "roz.anaj", "roz.thaila"})         # the box of a board is no thing to ask of
        self.assertEqual(self.of["roz.patthar"]["lines"], [3, 4])                        # the form's line and the one that says its name
        self.assertEqual(self.of["roz.anaj"]["lines"], [2, 3, 4])                         # by its other name too
        q = {x["id"]: x for x in self.data["sawaal"]}
        self.assertEqual([(q[i]["kism"], q[i]["n"]) for i in self.of["roz.patthar"]["sawaal"]], [("kyun", 4), ("doubt", 5)])      # the doubt's line is found by its words
        self.assertFalse([x for x in q.values() if x["q"].startswith("Bijli")])           # no line of this film speaks of that: it is not asked here
        self.assertEqual([q[i]["kism"] for i in self.of["roz.anaj"]["sawaal"]], ["kyun", "galat"])      # "daana" is the grain
        self.assertEqual(self.data["kahan"], {"Chakki": {"roz.patthar": [10, 30, 40, 80], "roz.anaj": [65, 13, 75, 27]}})
        self.assertEqual(len(q), 3)                                                       # a reason without a question asks nothing

    def test_a_thing_in_two_places_has_both(self):
        """11.10.4 b: two pores on one leaf; the tutor stopped on them (rehearsal, 1 January 2027)."""
        got = tutor.banao(film(), DO_JAGAH, WHERE, json.loads(json.dumps(ROWS)))["kahan"]["Chakki"]
        self.assertEqual(got, {"roz.patthar": [10, 30, 40, 80], "roz.anaj": [[52, 13, 62, 27], [85, 13, 95, 27]]})

    def test_in_another_language_the_things_are_found_by_the_forms_words(self):
        rows = json.loads(json.dumps(ROWS))
        rows[1].update(q="Why does the grain break under the stone?", lines=[{"text": "The weight of the stone is on it.", "hisse": ["Patthar"]}])
        data = tutor.banao(film(), MAPS, WHERE, rows, asli=ROWS, kosh={"Patthar": "Stone"})
        stone = next(c for c in data["cheez"] if c["id"] == "roz.patthar")
        self.assertEqual((stone["naam"], len(stone["sawaal"])), ("Stone", 2))
        self.assertEqual(data["sawaal"][0]["q"], "Why does the grain break under the stone?")

    def test_the_film_under_it_stays_letter_for_letter(self):
        page = "<html><body>film </script> x</body></html>"
        with_it = tutor.page_par(page, self.data)
        self.assertEqual((tutor.bina(with_it), tutor.padho(with_it)), (page, self.data))
        self.assertEqual(tutor.bina(tutor.page_par(with_it, self.data)), page)            # laid twice, it is there once
        bad = dict(self.data, sawaal=[{"id": "s1", "kism": "kyun", "q": "</script><b>", "a": ["x"], "n": 1}])
        self.assertEqual(tutor.padho(tutor.page_par(page, bad))["sawaal"][0]["q"], "</script><b>")

    def test_a_run_says_where_a_learner_finds_nothing(self):
        self.assertEqual(tutor.kitna(self.data), {"cheez": 3, "poochhe": 3, "sawaal": 3, "lines": 5, "khaali_lines": [1]})


class OnTheFilm(unittest.TestCase):
    def test_touch_ask_see_it_and_go_on_from_there(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed")
        player = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        page = tutor.page_par(studio_film.html(film(), player), tutor.banao(film(), DO_JAGAH, WHERE, json.loads(json.dumps(ROWS))))
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as play:
            at = Path(tmp) / "film.html"
            at.write_text(page, encoding="utf-8")
            try:
                browser = play.chromium.launch()
            except Exception as exc:
                self.skipTest(f"no browser: {type(exc).__name__}")
            tab, errors = browser.new_page(viewport={"width": 1400, "height": 860}), []
            tab.on("pageerror", lambda e: errors.append(str(e)))
            tab.goto(at.as_uri())
            tab.wait_for_function("!!window.BIETutor", timeout=60000)
            state = lambda: tab.evaluate("JSON.parse(JSON.stringify(BIETutor.state()))")
            tab.evaluate("()=>{playing=true;show(0,2);}")                                 # "Patthar ghoomkar ..." is being said
            tab.wait_for_timeout(300)
            r = tab.evaluate("(()=>{const r=document.getElementById('world').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()")
            tab.mouse.click(r[0] + r[2] * .25, r[1] + r[3] * .5)
            tab.wait_for_timeout(200)
            s = state()
            self.assertEqual((s["open"], s["pick"], s["ring"], s["here"]["n"]), (True, "roz.patthar", True, 3))
            self.assertFalse(tab.evaluate("playing"))                                     # the film waits
            ring = tab.evaluate("(()=>{const a=document.querySelector('.tring').getBoundingClientRect(),b=document.querySelector('.tutor').getBoundingClientRect();return [a.right,b.left]})()")
            self.assertLess(ring[0], ring[1])                                             # and the panel is beside the thing, not on it
            tab.get_by_text("Patthar ke neeche daana tootta kyun hai?").click()
            self.assertIn("The film comes to this in a moment.", tab.locator(".tutor").inner_text())
            tab.get_by_text("One step deeper: Halka patthar kyun nahi chalta?").click()
            self.assertIn("Uska bojh daane ki pakad se kam hai.", tab.locator(".tutor").inner_text())
            tab.get_by_text("See it in the film").click()
            tab.wait_for_function("lineOf(si,ki)===4&&!BIETutor.state().open", timeout=5000)
            tab.wait_for_function("BIETutor.state().open", timeout=20000)                 # the line has run, and the panel is there again
            self.assertEqual((state()["here"]["n"], tab.evaluate("lineOf(si,ki)"), tab.evaluate("F.hissa===undefined||F.hissa===null")), (3, 3, True))
            tab.get_by_text("Continue the film").click()
            tab.wait_for_timeout(150)
            self.assertEqual((tab.evaluate("playing"), tab.evaluate("lineOf(si,ki)"), state()["open"]), (True, 3, False))
            tab.evaluate("()=>{stop();show(0,2);}")                                         # the grain lies in two places: the one that is touched is ringed
            tab.wait_for_timeout(300)
            for x in (.90, .55):
                r = tab.evaluate("(()=>{const r=document.getElementById('world').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()")      # the panel is open: the picture is smaller
                tab.mouse.click(r[0] + r[2] * x, r[1] + r[3] * .2)
                tab.wait_for_timeout(150)
                mid = tab.evaluate("(()=>{const a=document.querySelector('.tring').getBoundingClientRect(),w=document.getElementById('world').getBoundingClientRect();return [(a.left+a.width/2-w.left)/w.width,BIETutor.state().pick]})()")
                self.assertEqual((round(mid[0], 1), mid[1]), (round(x, 1) if x > .6 else 0.6, "roz.anaj"))
            tab.evaluate("()=>{stop();D0=BIETutor.data.cheez.find(c=>c.id==='roz.thaila');D0.sawaal.length=0;show(0,4);BIETutor.kholo();}")
            tab.locator(".tchip", has_text="Thaila").click()                               # of this thing nothing is ready, and that is said
            self.assertIn("No question about Thaila is ready", tab.locator(".tutor").inner_text())
            browser.close()
        self.assertEqual(errors, [])


SHAK = [("Patthar", "agar_na", "Patthar halka ho to kya hoga?", "What if the stone were light?", 3), ("Anaj", "kyun_nahi", "Anaj ek saath kyun nahi daalte?", "Why not pour all the grain at once?", 2),
        ("Thaila", "kahan_se", "Thaile mein aata kahan se aata hai?", "Where does the flour in the sack come from?", 5), ("Patthar", "kya", "Upar wale patthar ka kaam kya hai?", "What is the work of the upper stone?", 3),
        ("Patthar", "number", "Patthar ek minute mein kitni baar ghoomta hai?", "How many times does the stone turn in a minute?", 3), ("Anaj", "farak", "Anaj aur aate mein farak kya hai?", "How is flour different from grain?", 5),
        ("Anaj", "shabd", "Peesna ka matlab kya hai?", "What does grinding mean?", 3), ("Aata", "kahan_gaya", "Aata pisne ke baad kahan jaata hai?", "Where does the flour go after grinding?", 5)]
TYPED = [("pathar halka hota to?", 0), ("agar patthar halka ho jaye toh kya hoga", 0), ("anaj ek sath q nahi dalte", 1), ("sara anaj ek saath kyu nhi daal sakte", 1), ("thaile me aata kaha se aaya", 2), ("upar wala pathar kya karta h", 3),
         ("patthar 1 minute me kitna ghumta hai", 4), ("kitni bar ghoomta hai pathar", 4), ("anaj or aate me kya antar h", 5), ("difference between grain and flour", 5), ("peesna kya hota hai matlab", 6), ("pisne ke bad aata kidhar jata hai", 7),
         ("what does the upper stone do", 3), ("where does flour go", 7), ("bijli ka bill kitna aata hai", None), ("aaj match kaun jeeta", None), ("mujhe neend aa rahi hai", None), ("photosynthesis kya hai", None), ("hello", None)]


class InHisOwnWords(unittest.TestCase):
    def test_a_doubt_typed_as_it_comes_finds_the_one_that_is_ready(self):
        """Sentences of our own, with the spellings people type; no learner has written one yet."""
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed")
        f = film()
        f["cheezein"]["roz.aata"] = {"names": ["Aata"], "lines": [5]}
        data = tutor.banao(f, MAPS, WHERE, json.loads(json.dumps(ROWS)), shak=[{"n": n, "cheez": c, "kism": k, "q": q, "q_en": e, "a": "x", "a_en": "x"} for c, k, q, e, n in SHAK])
        of = {q["id"]: q["q"] for q in data["sawaal"]}
        page = tutor.page_par(studio_film.html(f, (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")), data)
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as play:
            at = Path(tmp) / "film.html"
            at.write_text(page, encoding="utf-8")
            try:
                browser = play.chromium.launch()
            except Exception as exc:
                self.skipTest(f"no browser: {type(exc).__name__}")
            tab = browser.new_page()
            tab.goto(at.as_uri())
            tab.wait_for_function("!!window.BIETutor", timeout=60000)
            tab.evaluate("()=>{stop();show(0,4);BIETutor.kholo();}")
            for text, want in TYPED:
                got = [of[i] for i, _ in tab.evaluate("t=>BIETutor.milao(t)", text)]
                self.assertEqual(got[:1], [] if want is None else [SHAK[want][3]], text)
            tab.locator("#tapna").press_sequentially("anaj ek sath q nahi dalte")
            tab.locator("#tapna").press("Enter")
            self.assertIn("Do you mean this?", tab.locator(".tutor").inner_text())             # it asks; it does not answer another question than the one he had
            tab.get_by_text("None of these").click()
            self.assertIn("No checked answer to this is ready yet.", tab.locator(".tutor").inner_text())
            self.assertEqual(tab.evaluate("JSON.parse(localStorage.getItem('bie-doubts')).map(x=>[x.q,x.n])"), [["anaj ek sath q nahi dalte", 5]])
            self.assertFalse(tab.evaluate("playing"))                                          # a space typed into the field does not start the film
            browser.close()


class InTheFilmsRun(unittest.TestCase):
    def test_it_stands_beside_the_film(self):
        import vm_claude_film as vf
        notes = lambda rows: '<html><script type="application/json" id="data">' + json.dumps({"panna": {"rows": rows}}).replace("<", "\\u003c") + "</script></html>"
        with tempfile.TemporaryDirectory() as tmp:
            work, out = Path(tmp) / "w", Path(tmp) / "o"
            work.mkdir(), out.mkdir()
            for name, data in (("film.json", film()), ("maps.json", MAPS), ("chhaya.json", {"lines": [{"n": n, "duniya": "Chakki"} for n in WHERE]})):
                (work / name).write_text(json.dumps(data), encoding="utf-8")
            (out / "film.html").write_text("<body>film</body>", encoding="utf-8")
            (out / "panna.html").write_text(notes(ROWS), encoding="utf-8")
            said = vf.tutor_parat(work, out, notes(ROWS))
            self.assertEqual((said.get("cheez"), said.get("nahi")), (3, None))
            self.assertEqual((out / "film.html").read_text(encoding="utf-8"), "<body>film</body>")
            self.assertEqual(tutor.main([str(out / "film.html"), str(out / "tutor.json"), str(out / "with.html")]), 0)
            with_it = (out / "with.html").read_text(encoding="utf-8")
            self.assertEqual((tutor.bina(with_it), len(tutor.padho(with_it)["sawaal"])), ("<body>film</body>", 3))
            (out / "panna.html").unlink()
            self.assertIn("nahi", vf.tutor_parat(work, out, notes(ROWS)))                  # what stands in its way is said, and stops nothing


if __name__ == "__main__":
    unittest.main()
