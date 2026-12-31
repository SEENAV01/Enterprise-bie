"""Threads (bie/brain/saancha/taar.py): a picture's number runs as the model's motion runs, in Python and in the film's player."""
import sys
import unittest
from math import sin
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import soch_film, vastu  # noqa: E402
from bie.brain.saancha import bal, gati, taar  # noqa: E402

CAR = {"schema": gati.SCHEMA, "id": "t", "heading": ["0"], "ikai": {"x": "m", "t": "s"},
       "gati": {"tez": [{"t": [0, 6], "x": ["0", "0", "0", "0.08"]}], "barabar": [{"t": [0, 8], "x": ["2", "3"]}], "laut": [{"t": [0, 4], "x0": "0", "v0": "8", "a": "-4"}]}}
BALL = {"schema": bal.SCHEMA, "T": 3, "kahan_se": "zameen par", "cheezein": {"zameen": {"thos": True}, "gend": {"mass": 2, "jagah": [0, 5], "chaal": [1, 0]}},
        "bal": [{"id": "w", "kism": "vazan", "kisne": "zameen", "kispar": "gend", "g": [0, -10]}], "lagaav": [{"id": "farsh", "kism": "satah", "kisne": "zameen", "kispar": "gend", "n": [0, 1], "uchhal": 0.6}]}


class TheThread(unittest.TestCase):
    def test_a_motion_up_to_a_cube_is_exact_with_two_knots(self):
        for name in CAR["gati"]:
            knots = taar.gati_ki(CAR, name)
            self.assertEqual(len(knots), 2)
            lo, hi = map(float, gati.span(CAR, name))
            for i in range(21):
                t = lo + (hi - lo) * i / 20
                self.assertAlmostEqual(vastu.taar(knots)(t), float(gati.x(CAR, name, t)), places=9)

    def test_a_bounce_breaks_it_at_its_own_moment(self):
        run = bal.chalao(BALL)
        for puch in ({"kya": "jagah", "kiska": "gend", "disha": "y"}, {"kya": "chaal", "kiska": "gend", "disha": "y"}, {"kya": "gati_urja", "kiska": "gend"}, {"kya": "sthiti_urja", "kiska": "gend"}):
            knots = taar.bal_ki(run, puch)
            self.assertLess(len(knots), 12)
            for i in range(121):
                t = 3 * i / 120
                self.assertAlmostEqual(vastu.taar(knots)(t), bal.nikalo(run, dict(puch, t=t))["value"], delta=1e-4)
        up = vastu.taar(taar.bal_ki(run, {"kya": "chaal", "kiska": "gend", "disha": "y"}))
        self.assertAlmostEqual(up(1 - 1e-6), -10, places=4)
        self.assertAlmostEqual(up(1), 6, places=6)      # at the moment itself: after the hit

    def test_what_is_no_cubic_gets_more_knots(self):
        knots = taar.bunno(sin, [0, 6])
        self.assertGreater(len(knots), 3)
        for i in range(61):
            self.assertAlmostEqual(vastu.taar(knots)(i / 10), sin(i / 10), delta=5e-4)

    def test_from_one_place_to_another_it_takes_its_own_time(self):
        knots = taar.gati_ki(CAR, "tez")
        self.assertEqual([round(t, 6) for t in vastu.raah(knots, 0.64, 17.28)], [2, 6])
        self.assertEqual([round(t, 6) for t in vastu.raah(knots, 17.28, 5.12)], [6, 4])      # back in time, when it cannot be forward
        self.assertEqual(vastu.raah(knots, 0.64, 40), [])                                     # it never gets there: no motion
        back = taar.gati_ki(CAR, "laut")
        self.assertEqual([round(t, 6) for t in vastu.kab(back, 6)], [1, 3])                   # there going, and there coming back
        self.assertEqual([round(t, 6) for t in vastu.raah(back, 6, 8)], [1, 2])
        self.assertEqual([round(t, 6) for t in vastu.raah(back, 6, 0, now=3.0)], [3, 4])

    def test_a_thread_that_is_no_thread_is_refused(self):
        for bad in ({"tx": []}, {"tx": [[1, 0, 0], [0, 0, 0]]}, {"tx": [[0, "a", 0]]}, {"TX": [[0, 0, 0]]}, {"min": [[0, 0, 0]]}):
            with self.assertRaises(vastu.VastuError):
                vastu.dhaage(bad, "gend")


class InTheFilm(unittest.TestCase):
    def test_a_car_of_the_form_takes_its_motions_course(self):
        things = [{"naam": "Sadak", "card": "naap.rekha", "maan": {"se": 0, "tak": 20, "kadam": 5}}, {"naam": "Gaadi", "card": "naap.gaadi", "par": "Sadak", "gati": "tez", "maan": {"maan": 0.64}},
                  {"naam": "Graph", "card": "naap.graph", "maan": {"x_se": 0, "x_tak": 6, "y_se": 0, "y_tak": 20}}, {"naam": "Curve", "card": "naap.vakra", "par": "Graph", "gati": "tez"}, {"naam": "P", "card": "naap.bindu", "par": "Graph", "gati": "tez", "maan": {"maan": 2}}]
        got = soch_film.banao(things, [{"n": 1, "pal": [{"cheez": "Gaadi", "shabd": "gaadi", "kriya": "dikhna"}]}], ["gaadi chali"], CAR)
        by = {x["naam"]: x for x in vastu.for_player(got["vastu"])}
        self.assertEqual(by["Gaadi"]["chaal"]["maan"], taar.gati_ki(CAR, "tez"))
        self.assertEqual([k[2] for k in by["P"]["chaal"]["maan"]], [1, 1])      # a moment goes evenly
        self.assertIn("tak", by["Curve"]["chaal"])


class OnTheScreen(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("playwright is not installed here")
        page = (ROOT / "bie/brain/studio_player.html").read_text(encoding="utf-8")
        a, b = page.index("const TOK="), page.index("function thingsReplay(")
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch()
        cls.tab = cls.browser.new_page()
        cls.errors = []
        cls.tab.on("pageerror", lambda e: cls.errors.append(str(e)))
        cls.tab.set_content("<svg id=w><defs></defs></svg><script>const mixHex=a=>a;const NS='http://www.w3.org/2000/svg',$=i=>document.getElementById(i),wsvg=$('w'),reduced=false,dreamEvent=()=>{},ease=t=>t<0?0:t>1?1:t*t*(3-2*t);let F={};"
                            "function sv(t,a,p){const e=document.createElementNS(NS,t);for(const k in a||{})e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e;}\n" + page[a:b] + "\nwindow.T={thTaar,thKab,thRaah};</script>")

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "browser"):
            cls.browser.close()
            cls.pw.stop()

    def test_python_and_the_player_read_one_thread(self):
        run = bal.chalao(BALL)
        for knots, asked in ((taar.gati_ki(CAR, "laut"), 6.0), (taar.bal_ki(run, {"kya": "jagah", "kiska": "gend", "disha": "y"}), 1.2), (taar.bunno(sin, [0, 6]), 0.5)):
            ts = [knots[0][0] - 1 + (knots[-1][0] - knots[0][0] + 2) * i / 80 for i in range(81)]
            got = self.tab.evaluate("([K,t,v,a,b])=>({at:t.map(T.thTaar(K)),kab:T.thKab(K,v),raah:T.thRaah(K,a,b,null)||[]})", [knots, ts, asked, knots[0][1], asked])
            for x, t in zip(got["at"], ts):
                self.assertAlmostEqual(x, vastu.taar(knots)(t), places=9)
            for theirs, ours in ((got["kab"], vastu.kab(knots, asked)), (got["raah"], vastu.raah(knots, knots[0][1], asked))):
                self.assertEqual(len(theirs), len(ours))
                for x, y in zip(theirs, ours):
                    self.assertAlmostEqual(x, y, places=7)

    def play(self, spec, thing, maan, at, before=None, **more):
        """Where every thing is at these shares of one change of ``thing``, in the player itself."""
        things = vastu.for_player(spec)
        return self.tab.evaluate("""([V,C,b,at,first])=>{F={vastu:C};thingsBuild({vastu:V});const t=5000;thingsStep(t);if(first){thingsSet(Object.assign({ms:1},first),t-900);thingsStep(t-100);}thingsSet(Object.assign({ms:1000},b),t);
            return at.map(u=>{thingsStep(t+1000*u);const o={};for(const n in TH.items)o[n]=Object.assign({},TH.items[n].now);return o;});}""", [things, vastu.cards_of(x["card"] for x in things), dict(more, thing=thing, maan=maan), at, before])

    def test_a_car_goes_as_its_motion_goes(self):
        def road(name, start):
            return {"cheezein": [{"naam": "Sadak", "card": "naap.rekha", "maan": {"se": 0, "tak": 30, "kadam": 5}}, {"naam": "Gaadi", "card": "naap.gaadi", "par": "Sadak", "maan": {"maan": start}, "chaal": {"maan": taar.gati_ki(CAR, name)}}]}
        share = [0.25, 0.5, 0.75, 1]
        for name, start, end, t0, t1 in (("tez", 0.64, 17.28, 2, 6), ("barabar", 2, 26, 0, 8)):
            for u, now in zip(share, self.play(road(name, start), "Gaadi", {"maan": end}, share)):
                self.assertAlmostEqual(now["Gaadi"]["maan"], float(gati.x(CAR, name, t0 + (t1 - t0) * u)), places=5)

    def test_a_ball_from_the_roof_to_the_ground_goes_up_first(self):
        """Until 29 December 2026 a ball on a standing line went straight from the roof to the ground, and one that turned at its top did not move at all."""
        thrown = dict(CAR, gati={"gend": [{"t": [0, 5], "x0": "25", "v0": "20", "a": "-10"}]})
        way = taar.gati_ki(thrown, "gend")
        self.assertEqual([round(t, 6) for t in vastu.kab(way, 45)], [2])          # its top, where it is for no time
        self.assertEqual([round(t, 6) for t in self.tab.evaluate("([K,v])=>T.thKab(K,v)", [way, 45])], [2])
        self.assertEqual(vastu.raah(way, 43.75, 43.75, 1.5, 2.5), [1.5, 2.5])     # it passed its top, and is at that height again
        spec = lambda start: {"cheezein": [{"naam": "Line", "card": "naap.rekha", "maan": {"se": 0, "tak": 50, "khadi": 1}}, {"naam": "Gend", "card": "naap.bindu", "par": "Line", "maan": {"maan": start}, "chaal": {"maan": way}}]}
        down = self.play(spec(25), "Gend", {"maan": 0}, [0.2, 0.4, 1], kshan=5)
        self.assertEqual([round(q["Gend"]["maan"], 4) for q in down], [40, 45, 0])
        turn = self.play(spec(43.75), "Gend", {"maan": 43.75}, [0.5, 1], before={"thing": "Gend", "maan": {"maan": 43.75}, "kshan": 1.5}, kshan=2.5)
        self.assertEqual([round(q["Gend"]["maan"], 4) for q in turn], [45, 43.75])

    def test_an_earlier_moment_is_a_new_beginning_and_is_not_run_back_to(self):
        """The ball lay on the ground and the line threw it again from the roof: it rose from the ground, over its top and down to the roof, before it was thrown (2.4 g line 33, 31 December 2026)."""
        thrown = dict(CAR, gati={"gend": [{"t": [0, 5], "x0": "25", "v0": "20", "a": "-10"}]})
        way = taar.gati_ki(thrown, "gend")
        spec = {"cheezein": [{"naam": "Line", "card": "naap.rekha", "maan": {"se": 0, "tak": 50, "khadi": 1}}, {"naam": "Gend", "card": "naap.bindu", "par": "Line", "maan": {"maan": 25}, "chaal": {"maan": way}}]}
        again = self.play(spec, "Gend", {"maan": 25}, [0.02, 0.3, 0.7, 1], before={"thing": "Gend", "maan": {"maan": 0}, "kshan": 5}, kshan=0)
        self.assertEqual([round(q["Gend"]["maan"], 4) for q in again], [25] * 4)
        on = self.play(spec, "Gend", {"maan": 0}, [0.4, 1], before={"thing": "Gend", "maan": {"maan": 45}, "kshan": 2}, kshan=5)      # and what comes later is gone to along its motion
        self.assertEqual([round(q["Gend"]["maan"], 4) for q in on], [37.8, 0])

    def test_a_bar_closes_in_on_its_middle_all_the_way(self):
        """Its start went evenly and its length by equal ratios: in between it slid aside from the moment it is about (2.2g line 24)."""
        spec = {"cheezein": [{"naam": "Samay", "card": "naap.rekha", "maan": {"se": 2, "tak": 6}}, {"naam": "Patti", "card": "naap.patti", "par": "Samay", "maan": {"shuru": 3, "lambai": 2}}]}
        for maan, middle in (({"shuru": 3.995, "lambai": 0.01}, 4), ({"lambai": 0.01}, None)):
            for now in self.play(spec, "Patti", maan, [0.1, 0.3, 0.5, 0.8, 1]):
                p = now["Patti"]
                self.assertAlmostEqual(p["shuru"] + p["lambai"] / 2 if middle else p["shuru"], middle or 3, places=6)

    def test_all_that_follow_a_clock_are_at_its_moment(self):
        run = bal.chalao(BALL)
        spec = {"cheezein": [{"naam": "Ghadi", "card": "naap.ghadi", "x": 85, "y": 25}, {"naam": "Oonchai", "card": "naap.rekha", "maan": {"se": 0, "tak": 6, "kadam": 1}},
                             {"naam": "Gend", "card": "naap.bindu", "par": "Oonchai", "taar": {"ty": taar.bal_ki(run, {"kya": "jagah", "kiska": "gend", "disha": "y"})}, "jod": {"maan": "ty({Ghadi.pal})"}}]}
        for u, now in zip([0.2, 0.4, 0.9], self.play(spec, "Ghadi", {"pal": 3}, [0.2, 0.4, 0.9])):
            self.assertAlmostEqual(now["Ghadi"]["pal"], 3 * u, places=6)      # a clock goes evenly
            self.assertAlmostEqual(now["Gend"]["maan"], bal.nikalo(run, {"kya": "jagah", "kiska": "gend", "disha": "y", "t": 3 * u})["value"], places=4)
        world = vastu.things(spec)
        vastu.change(world, "Ghadi", {"pal": 2})
        self.assertAlmostEqual(world["Gend"]["maan"]["maan"], bal.nikalo(run, {"kya": "jagah", "kiska": "gend", "disha": "y", "t": 2})["value"], places=4)
        self.assertEqual(self.errors, [])


if __name__ == "__main__":
    unittest.main()
