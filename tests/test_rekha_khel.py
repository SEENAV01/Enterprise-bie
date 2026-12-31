"""Draw the graph, and the thing goes as you drew it (bie/brain/rekha_khel.py): made by code from a heading's motion, for any motion."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from bie.brain import rekha_khel as rk  # noqa: E402
from bie.brain.saancha import gati  # noqa: E402

# a motion of no book: a lift that rises, waits and comes down a part of the way
LIFT = {"schema": "bie.gati/1", "heading": ["9.9"], "ikai": {"x": "m", "t": "s", "v": "m/s", "a": "m/s²"}, "had": "",
        "cheezein": {"gaadi": {"naam": "Gaadi: aage, ruki, phir peeche", "chhota": "gaadi"}},
        "gati": {"gaadi": [{"t": [0, 2], "x0": "5", "v0": "0", "a": "2"}, {"t": [2, 4], "a": "-2"}, {"t": [4, 6], "a": "0"}, {"t": [6, 8], "a": "-1"}]}}


def ek(name, kism, cheez):
    return next(k for k in rk.banao(gati.lao(name))["kadam"] if k["kism"] == kism and k["cheez"] == cheez)


class FromAMotion(unittest.TestCase):
    def test_a_headings_game_is_made_with_nobody_asked(self):
        game = rk.banao(gati.lao("keph102_2_4"))
        self.assertEqual([(k["kism"], k["cheez"]) for k in game["kadam"]], [("kheencho", "gaadi"), ("kheencho", "ball"), ("kahan", "ball")])
        self.assertEqual((game["kadam"][0]["t"], game["kadam"][0]["v"]), ([0, 2, 4, 6], [20, 10, 0, 0]))
        self.assertEqual(game["kadam"][1]["manch"], {"kism": "oopar", "cheez": "gola"})
        self.assertIn("bina_brake", game["nahi"])                     # one level line: nothing to draw, and it says so

    def test_a_motion_of_no_book(self):
        game = rk.banao(LIFT)
        k = game["kadam"][0]
        self.assertEqual([h["kism"] for h in k["hisse"]], ["tez", "dheema", "ruka", "tez"])
        self.assertEqual([h["x"] for h in k["hisse"]], [4, 4, 0, -2])
        self.assertTrue(all(not rk.problems(k) for k in game["kadam"]))

    def test_a_turn_on_the_way_is_cut_in_two_colours(self):
        k = ek("keph102_2_4", "kheencho", "ball")
        self.assertEqual([(h["se"], h["tak"], h["x"]) for h in k["hisse"]], [(0, 2, 20), (2, 5, -45)])

    def test_the_place_is_the_area_under_the_line(self):
        for name in ("keph102_2_1", "keph102_2_3", "keph102_2_4"):
            model = gati.lao(name)
            for k in rk.banao(model)["kadam"]:
                if k["kism"] != "kheencho":
                    continue
                d, t0 = rk.dhaancha(model, k["cheez"]), gati.tukde(model, k["cheez"])[0][0]
                for i in range(21):
                    t = d["T"] * i / 20
                    self.assertEqual(rk.jagah_of(d, t), gati.x(model, k["cheez"], t0 + t), (name, k["cheez"], t))

    def test_what_a_finger_cannot_draw_is_refused_with_its_reason(self):
        for gave, says in ((dict(LIFT, gati={"gaadi": [{"t": [0, 3], "x": ["0", "0", "0", "1"]}]}), "no straight line"),
                           (dict(LIFT, gati={"gaadi": [{"t": [0, 4], "x0": "0", "v0": "3", "a": "0"}, {"t": [4, 7], "v0": "-2", "a": "0", "jhatka": True}]}), "cannot"),
                           (dict(LIFT, gati={"gaadi": [{"t": [0, 4], "x0": "0", "v0": "3", "a": "0"}]}), "nothing to draw"),
                           (dict(LIFT, cheezein={"gaadi": {"naam": "Gaadi", "anumaan": True}}), "BIE's own choosing")):
            with self.assertRaisesRegex(rk.RekhaError, says):
                rk.banao(gave)

    def test_the_other_ask_keeps_the_physics(self):
        """Begun faster, a brake is as strong and a fall as quick: only the start is other."""
        d = rk.dhaancha(gati.lao("keph102_2_4"), "gaadi")
        new = rk.badla(d)
        self.assertEqual(new["v"], [30, 20, 10, 0])
        d = rk.dhaancha(gati.lao("keph102_2_4"), "ball")
        self.assertEqual([b - a for a, b in zip(rk.badla(d)["v"], rk.badla(d)["v"][1:])], [b - a for a, b in zip(d["v"], d["v"][1:])])

    def test_where_no_velocity_can_be_drawn_its_place_is(self):
        """2.2: a car that goes steadily, and one who walks to the shop, waits, and comes home."""
        game = rk.banao(gati.lao("keph102_2_2"))
        self.assertEqual([(k["kism"], k["kya"], k["cheez"]) for k in game["kadam"]], [("kheencho", "x", "uniform"), ("kheencho", "x", "paidal")])
        k = game["kadam"][1]
        self.assertEqual((k["t"], k["v"]), ([0, 120, 240, 360, 480, 600], [0, 150, 300, 300, 150, 0]))
        self.assertEqual([h["kism"] for h in k["hisse"]], ["aage", "ruka", "peeche"])
        self.assertEqual(k["manch"]["cheez"], "insaan")
        self.assertIsNotNone(rk.chalne_wala([game]))
        model = gati.lao("keph102_2_2")
        for i in range(101):                                          # the straight pieces lie on the true way, to the eye
            self.assertLess(abs(rk.jagah_of(rk.dhaancha_x(model, "paidal"), 6 * i) - gati.x(model, "paidal", 6 * i)), 12)
        with self.assertRaisesRegex(rk.RekhaError, "few straight pieces"):
            rk.dhaancha_x(model, "gaadi")                             # x = 0.08 t³ is a curve: no straight pieces are given out for it

    def test_no_wrong_idea_ends_beside_the_right_place(self):
        k = ek("keph102_2_4", "kahan", "ball")
        self.assertEqual((k["x0"], k["ant"], k["v"]), (25, 100, [40, 30, 20, 10, 0, -10]))
        self.assertEqual(k["galat"]["raasta"], 110)                     # all the way gone: it turns AT a place of time, and that turn is seen
        for one in [k, *k["aur"]]:
            for x in one["galat"].values():
                self.assertGreater(abs(x - one["ant"]), 2 * one["paas"])      # nearer to the right place than to any wrong idea's

    def test_whoever_was_wrong_is_asked_on_another_graph(self):
        """Navin, 31 December 2026: "Teesre sawaal mein galat jawab par bhi completion mil rahi hai. Retry ka mauka do."""
        for name, cheez in (("keph102_2_1", "gaadi"), ("keph102_2_3", "upar_gend"), ("keph102_2_4", "ball")):
            k = ek(name, "kahan", cheez)
            true = rk.dhaancha(gati.lao(name), cheez)
            slope = [b - a for a, b in zip(true["v"], true["v"][1:])]
            self.assertGreaterEqual(len(k["aur"]), 2, name)
            places = [one["ant"] for one in [k, *k["aur"]]]
            self.assertEqual(len(set(places)), len(places))             # the place he was just shown is not right again
            for one in [k, *k["aur"]]:
                self.assertEqual(rk.problems(dict(k, **one)), [], name)
                self.assertEqual([b - a for a, b in zip(one["v"], one["v"][1:])], [float(q) for q in slope[:len(one["v"]) - 1]])      # the same brake, the same fall
                self.assertTrue(rk._alag(one), (name, one["galat"]))    # and the place he says tells which idea he had

    def test_nothing_is_asked_that_goes_under_the_ground(self):
        for one in [ek("keph102_2_4", "kahan", "ball"), *ek("keph102_2_4", "kahan", "ball")["aur"]]:
            d = dict(x0=F(25), t=[F(q) for q in one["t"]], v=[F(q) for q in one["v"]])
            self.assertGreaterEqual(min(rk.jagah_of(d, d["t"][-1] * i / 50) for i in range(51)), 0)

    def test_a_line_drawn_without_looking_never_wins(self):
        k = deepcopy(ek("keph102_2_4", "kheencho", "gaadi"))
        self.assertEqual(rk.andhe(k), [])
        k["v"] = [10, 10, 10, 10]
        self.assertTrue(rk.problems(k))
        k["v"] = [k["y"][1] * i / 3 for i in range(4)]
        self.assertTrue(rk.problems(k))

    def test_a_ramp_that_is_only_in_the_models_words(self):
        self.assertEqual(ek("keph102_2_3", "kheencho", "upar_gend")["manch"], {"kism": "ramp", "cheez": "gola"})
        self.assertEqual(ek("keph102_2_3", "kheencho", "girti_gend")["manch"], {"kism": "ramp", "cheez": "gola", "neeche": True})


@unittest.skipUnless(shutil.which("node"), "node is not installed here")
class InTheBrowser(unittest.TestCase):
    def puch(self, body):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x.js"
            path.write_text((ROOT / "bie/brain/khel/rekha_hisaab.js").read_text(encoding="utf-8") + body, encoding="utf-8")
            got = subprocess.run(["node", str(path)], capture_output=True, text=True, timeout=60)
        self.assertEqual(got.returncode, 0, got.stderr[:600])
        return json.loads(got.stdout)

    def test_both_engines_put_it_in_one_place(self):
        model = gati.lao("keph102_2_4")
        k, d = ek("keph102_2_4", "kheencho", "ball"), rk.dhaancha(model, "ball")
        tries = [[20, 10, 0, -10, -20, -30], [20, 20, 20, 0, -10, 30], [0, 0, 10, -40, 0, 0]]
        got = self.puch(f";const k={json.dumps(k)},A={json.dumps(tries)};console.log(JSON.stringify(A.map(V=>[0,.7,2,3.3,5].map(t=>Rekha.x(k,V,t)))))")
        for V, xs in zip(tries, got):
            e = dict(d, v=[F(v) for v in V])
            for t, x in zip((0, "0.7", 2, "3.3", 5), xs):
                self.assertAlmostEqual(float(rk.jagah_of(e, F(t))), x, places=9)

    def test_a_wrong_idea_goes_to_its_own_place(self):
        """The motion made of a wrong idea ends where Python says that idea ends, and begins where the thing begins (or, for one, at zero)."""
        for name, cheez in (("keph102_2_1", "gaadi"), ("keph102_2_3", "upar_gend"), ("keph102_2_4", "ball")):
            k = ek(name, "kahan", cheez)
            got = self.puch(f";const A={json.dumps([dict(k, **o) for o in [k, *k['aur']]])};console.log(JSON.stringify(A.map(k=>Object.keys(k.galat).map(i=>[Rekha.socha(k,i,k.t[k.t.length-1]).x-k.galat[i],i==='shuru'?0:Rekha.socha(k,i,0).x-k.x0]))))")
            for q in (x for a in got for b in a for x in b):
                self.assertAlmostEqual(q, 0, places=9)

    def test_a_wrong_line_is_told_by_what_is_wrong_in_it(self):
        ball, gaadi = ek("keph102_2_4", "kheencho", "ball"), ek("keph102_2_4", "kheencho", "gaadi")
        got = self.puch(f";const b={json.dumps(ball)},g={json.dumps(gaadi)};console.log(JSON.stringify([Rekha.jeet(b,b.v),Rekha.soch(b,b.v),Rekha.soch(b,[20,10,0,10,20,30]),Rekha.farq(b,[20,10,0,10,20,30]),"
                        "Rekha.farq(g,[20,20,0,0]),Rekha.farq(g,[20,10,0,10]),Rekha.soch(g,[0,20,30,30])]))")
        self.assertEqual(got[:3], [True, "", "plus"])
        self.assertEqual((got[3]["n"], got[3]["kism"]), (1, "ulti"))
        self.assertEqual((got[4]["pal"], got[4]["pal_tum"], got[4]["pal_asli"], got[4]["asli_x"], got[4]["tum_x"]), (2, 20, 10, 40, 60))
        self.assertEqual((got[5]["n"], got[5]["kism"]), (1, "ruka"))
        self.assertEqual(got[6], "raasta")                              # the road drawn in place of the velocity


    def test_on_a_position_graph_the_slope_is_the_velocity(self):
        k = rk.banao(gati.lao("keph102_2_2"))["kadam"][1]
        got = self.puch(f";const k={json.dumps(k)};console.log(JSON.stringify([Rekha.v(k,k.v,60),Rekha.v(k,k.v,300),Rekha.v(k,k.v,500),Rekha.x(k,k.v,60),Rekha.soch(k,[0,150,300,300,350,350]),Rekha.soch(k,k.v),Rekha.farq(k,[0,150,300,300,300,300])]))")
        self.assertEqual(got[:6], [1.25, 0, -1.25, 75, "doori", ""])
        self.assertEqual((got[6]["n"], got[6]["pal"], got[6]["pal_asli"]), (2, 480, 150))


class ThePage(unittest.TestCase):
    def test_the_page_is_whole_and_names_no_heading(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "x.html"
            made = rk.page([rk.banao(LIFT)], out)
            html = out.read_text(encoding="utf-8")
        self.assertGreater(made["size"], 50000)
        self.assertNotIn("/*__", html)
        self.assertIsNone(re.search(r'src="https?://', html))
        code = (ROOT / "bie/brain/khel/rekha_khel.js").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"\b(?:brake|chhat|keph)\b", code, re.I))
        for word in ("rekha ", "bindu", "raftaar ", "anupaat"):          # the learner's words are plain (NIYAM S-21)
            self.assertNotIn(word, " ".join(re.findall(r"'([A-Z][^']{8,})'", code)).lower())

    def test_a_wrong_place_is_not_the_end_of_the_ask(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed here")
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            out = Path(tmp, "khel.html")
            rk.page([rk.banao(gati.lao("keph102_2_4"))], out)
            try:
                browser = pw.chromium.launch()
            except Exception as exc:                                    # no browser on this machine
                self.skipTest(str(exc)[:80])
            tab, errors = browser.new_page(viewport={"width": 1280, "height": 800}), []
            tab.on("pageerror", lambda e: errors.append(str(e)))
            tab.goto(out.as_uri())
            tab.evaluate("window.TEZ=20;KHEL.jao(2)")
            state = lambda: tab.evaluate("KHEL.state()")

            def says(place):
                tab.evaluate(f"KHEL.rakho({place})")
                tab.click("#chalao")
                tab.wait_for_function("KHEL.state().phase==='khula'")
                return state(), tab.inner_text("#bol")
            first = state()
            got, said = says(first["galat"]["raasta"])
            self.assertEqual((got["ho"], got["bhoot"]), (False, "raasta"))
            self.assertIn("kabhi wapas na aati", said)
            self.assertEqual(tab.inner_text("#chalao"), "Phir koshish karo")
            tab.evaluate(f"KHEL.rakho({first['ant']})")
            tab.click("#chalao")                                        # not the same graph again: its answer has been seen
            new = state()
            self.assertEqual((new["phase"], new["jhanda"], new["ho"]), ("rakho", None, False))
            self.assertNotEqual(new["ant"], first["ant"])
            tab.click("#madad")
            tab.click("#madad")                                         # the numbers were given: right, but asked once more
            got, said = says(new["ant"])
            self.assertFalse(got["ho"])
            self.assertEqual(tab.inner_text("#chalao"), "Naya graph")
            tab.click("#chalao")
            got, said = says(state()["ant"])
            self.assertTrue(got["ho"])
            self.assertEqual([q["ho"] for q in tab.evaluate("KHEL.log")], [False, False, True])
            self.assertEqual(errors, [])
            browser.close()

    def test_the_writers_step_leaves_it_beside_the_slips(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import vm_claude_parchi
        import vm_claude_tags
        with tempfile.TemporaryDirectory() as tmp:
            got = vm_claude_parchi.rekha(gati.lao("keph102_2_4"), Path(tmp))
            self.assertEqual(got["rekha"]["kadam"], 3)
            for name in ("khel-rekha.json", "khel-rekha.html"):
                self.assertTrue((Path(tmp) / name).exists())
                self.assertIn(name, vm_claude_tags.PUBLISH)
            self.assertEqual(vm_claude_parchi.rekha(None, Path(tmp)), {})
            self.assertEqual(vm_claude_parchi.rekha(dict(LIFT, gati={"gaadi": [{"t": [0, 4], "x0": "0", "v0": "0", "a": "0"}]}), Path(tmp))["rekha"]["kadam"], 0)      # said, not guessed


if __name__ == "__main__":
    unittest.main()
