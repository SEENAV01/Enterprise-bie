"""A world the child sets, lets run and reads (bie/brain/khel_duniya.py): the run, its browser twin, the wrong ideas, the checks."""
import copy
import json
import math
import random
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from bie.brain import khel_duniya as kd
from bie.brain import vastu

ROOT = Path(__file__).resolve().parents[1]
FORMS = {n: json.loads((ROOT / "tests/fixtures/duniya" / f"{n}.json").read_text(encoding="utf-8")) for n in ("brake", "chai", "dukaan")}
KADAM = [(d, k) for d in FORMS.values() for k in d["kadam"]]


def step(form: str, i: int) -> tuple:
    return FORMS[form], FORMS[form]["kadam"][i]


class TheRun(unittest.TestCase):
    def test_the_stopping_distance_is_the_formulas(self):
        d, k = step("brake", 0)
        for v, der, b in ((10, 0.5, 5), (20, 1.0, 4), (14, 0.75, 7)):
            run = kd.chalao(d, kd.maan_of(d, k, {"v0": v, "der": der, "b": b, "L": 500, "nishan": 12}))
            self.assertAlmostEqual(run["ant"]["x"], 12 + v * der + v * v / (2 * b), places=6)
            self.assertAlmostEqual(run["T"], 12 / v + der + v / b, places=6)
            self.assertEqual([g[0] for g in run["ghatna"]], ["board tak", "driver ki der", "brake"])

    def test_a_crash_ends_it_at_its_own_moment(self):
        d, k = step("brake", 0)
        run = kd.chalao(d, kd.maan_of(d, k, {"nishan": 38}))
        self.assertEqual((run["ant"]["takkar"], run["ghatna"][-1][0]), (1.0, "takkar"))
        self.assertAlmostEqual(run["ant"]["x"], 40, places=6)
        self.assertEqual(kd.pal(d, run, run["T"] / 2)["takkar"], 0)      # it is not struck before it is struck
        self.assertEqual(kd.pal(d, run, run["T"])["takkar"], 1)

    def test_what_nears_its_room_slows_as_it_nears(self):
        d, k = step("chai", 0)
        maan = kd.maan_of(d, k, {"alarm": 16})
        run = kd.chalao(d, maan)
        for t in (0, 2, 7.3, 16):
            self.assertAlmostEqual(kd.pal(d, run, t)["T"], 20 + 70 * (60 / 70) ** (t / 2), places=4)

    ROLL = {"schema": "bie.duniya/1", "had": 2.2, "halat": {"x": 0, "v": 1.0}, "chaal": [{"id": "kheench", "dar": {"x": "v"}, "tak": "t - 0.5"}, {"id": "dheema", "dar": {"x": "v", "v": -0.8}, "tak": "-v", "phir": {"v": 0}}, {"id": "ruka", "dar": {}}]}

    def test_time_that_runs_out_ends_no_stage(self):
        """A car that still rolls when the world's time is over is not at rest: what jumps at a stage's end jumps only where the stage has ended (Astra's task 25 found 76 of 180 such readings wrong)."""
        for T in (0.4, 0.8, 1.2, 1.7, 2.2):
            got = kd.chalao(dict(self.ROLL, had=T), {})["ant"]
            self.assertAlmostEqual(got["v"], max(0.0, 1 - 0.8 * max(0.0, T - 0.5)), places=9)

    @unittest.skipUnless(shutil.which("node"), "node is not installed here")
    def test_and_so_on_the_page(self):
        js = kd.engine_js() + (ROOT / "bie/brain/khel/khel_duniya.js").read_text(encoding="utf-8").replace("if (typeof module !== 'undefined') module.exports = Duniya;", "")
        run = "console.log(JSON.stringify([0.8,1.7,2.2].map(T=>Duniya.chalao(Object.assign(" + json.dumps(self.ROLL) + ",{had:T}),{}).ant.v)))"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x.js"
            path.write_text("const module = undefined;\n" + js + run, encoding="utf-8")
            got = json.loads(subprocess.run(["node", str(path)], capture_output=True, text=True, timeout=60, check=True).stdout)
        for v, true in zip(got, (0.76, 0.04, 0.0)):
            self.assertAlmostEqual(v, true, places=9)

    def test_a_graph_is_the_world_run_at_each_value(self):
        d, k = step("brake", 1)
        line = kd.rekhaen(d, k, kd.maan_of(d, k))["doori"]
        at = vastu.taar(line)
        for v in (3, 10, 16.7, 20):
            self.assertAlmostEqual(at(v), v * 0.5 + v * v / 10, places=3)
        idea = vastu.taar(kd.rekhaen(d, k, kd.maan_of(d, k), k["soch"][0])["doori"])      # its own idea: a straight line
        for v in (4, 10, 20):
            self.assertAlmostEqual(idea(v), 1.5 * v, places=3)


class WhatAChildDoes(unittest.TestCase):
    def test_every_form_can_be_read_and_its_first_places_are_right(self):
        for d in FORMS.values():
            self.assertEqual(kd.problems(d), [], d["id"])
        d, k = step("brake", 0)
        got = kd.hal(d, k, kd.maan_of(d, k))
        self.assertAlmostEqual(got["beech"], 40 - 2 - 15, places=5)
        self.assertEqual([round(x, 4) for x in got["jeet"][0]], [21, 25])

    def test_a_wrong_idea_is_the_world_with_one_thing_changed(self):
        d, k = step("brake", 0)
        maan = kd.maan_of(d, k, {"v0": 20, "L": 80})
        ideas, solved = kd.soch_ke_hal(d, k, maan), kd.hal(d, k, maan)
        self.assertAlmostEqual(ideas["der"], 78 - 40, places=4)          # no delay
        self.assertAlmostEqual(ideas["seedha"], 78 - 10 - 20, places=4)  # twice the speed, twice the braking
        for name, at in ideas.items():
            self.assertEqual(kd.pehchano(k, solved, ideas, at), {"kya": "soch", "soch": name})
        self.assertEqual(kd.pehchano(k, solved, ideas, solved["beech"])["kya"], "jeet")
        self.assertEqual(kd.pehchano(k, solved, ideas, solved["jeet"][0][1] + 0.8)["kya"], "paas")      # a finger's slip is no wrong idea
        self.assertEqual(kd.pehchano(k, solved, ideas, 8)["kya"], "kam")

    def test_an_idea_that_is_true_here_is_not_held_against_the_child(self):
        d, k = step("brake", 0)
        self.assertNotIn("seedha", kd.soch_ke_hal(d, k, kd.maan_of(d, k)))       # at the speed seen before it says what is true

    def test_new_situations_can_be_won_and_test_the_thought(self):
        for d, k in KADAM:
            got = kd.sthitiyan(d, k, 6, seed=3)["list"]
            self.assertEqual(len(got), 6, k["id"])
            for q in got:
                self.assertTrue(kd.natija(d, k, q["maan"], q["hal"]["beech"])["jeet"])
                self.assertFalse(kd.natija(d, k, q["maan"], kd._num(k["haath"]["shuru"], kd._bare(d, q["maan"])))["jeet"])
            for a, b in zip(got, got[1:]):            # the last answer's place never wins the next one
                share = lambda q: [(x - q["hal"]["se"]) / (q["hal"]["tak"] - q["hal"]["se"]) for x in q["hal"]["jeet"][0]]
                self.assertTrue(share(a)[1] <= share(b)[0] + 1e-9 or share(b)[1] <= share(a)[0] + 1e-9)
            played = kd.khiladi(d, k, got)
            self.assertEqual(played["sahi"], 1)
            for name, x in played["soch"].items():
                self.assertEqual((x["jeeta"], x["pehchana"]), (0, x["aaya"]), name)

    def test_headings_no_one_chose_are_written_as_data_alone(self):
        """Every ninth of the ninety headings that wait for this move, written after the engine was done and with no change to it."""
        given = json.loads((ROOT / "tests/fixtures/duniya/anjaan.json").read_text(encoding="utf-8"))["forms"]
        self.assertEqual(len(given), 8)
        for d in given:
            k = d["kadam"][0]
            self.assertEqual(kd.problems(d), [], d["id"])
            self.assertEqual(kd.khiladi_problems(kd.khiladi(d, k, kd.sthitiyan(d, k, 12)["list"])), [], d["id"])

    def test_a_step_that_a_remembered_place_wins_is_refused(self):
        d = copy.deepcopy(FORMS["dukaan"])            # nothing costs anything: the best price is always the middle of the reach
        k = d["kadam"][0]
        k["haath"]["tak"], k["maan"]["lagat"], k["lakshya"]["chhoot"], k["theek"] = "tak", "0", "0.05 * tak", ["tak <= 100"]
        k["soch"] = k["soch"][:1]
        got = kd.sthitiyan(d, k, 8, tries=20)
        self.assertEqual(len(got["list"]), 1)
        self.assertIn("without the same answer", " ".join(kd.khiladi_problems(kd.khiladi(d, k, got["list"]))))
        with self.assertRaises(kd.DuniyaError):
            kd.page([d], Path(tempfile.gettempdir()) / "x.html", n=8)

    def test_a_situation_two_ideas_cannot_be_told_apart_in_is_refused(self):
        d, k = step("brake", 0)
        k = copy.deepcopy(k)
        k["soch"][2]["badlo"] = {"der": "der / 50"}
        self.assertIn("give one answer here", " ".join(kd.sthiti_problems(d, k, kd.maan_of(d, k))))

    def test_words_on_words_are_seen_before_a_child_sees_them(self):
        d, k = step("chai", 1)
        k = copy.deepcopy(k)
        next(x for x in k["cheezein"] if x["naam"] == "Shuru")["maan"].update(naam="abhi: 90 °C")
        self.assertIn("words stand on", " ".join(kd.sthiti_problems(d, k, kd.maan_of(d, k))))


class AFormWithAFault(unittest.TestCase):
    def test_every_spoiled_field_is_told_and_none_is_a_crash(self):
        def paths(o, p=()):
            for key in (o if isinstance(o, dict) else range(len(o)) if isinstance(o, list) else ()):
                yield p + (key,)
                yield from paths(o[key], p + (key,))
        rng, told, looked = random.Random(5), 0, 0
        d = FORMS["brake"]
        for path in [p for p in paths(d) if "peeche" not in p]:
            for bad in rng.sample([None, "", [], {}, True, "nahi_hai + 1", "1 / (", "gone"], 2):
                x = copy.deepcopy(d)
                at = x
                for key in path[:-1]:
                    at = at[key]
                if bad == "gone":
                    at.pop(path[-1])
                else:
                    at[path[-1]] = bad
                looked += 1
                found = kd.problems(x)                # a sentence or nothing, never an exception
                told += bool(found)
                self.assertTrue(all(isinstance(f, str) for f in found))
        self.assertGreater(told / looked, 0.7)

    def test_the_sentence_says_where(self):
        d = copy.deepcopy(FORMS["brake"])
        d["chaal"][1]["tak"] = "t - t0 - deri"
        self.assertEqual(kd.problems(d), ["chaal 2: tak: no number is named 'deri'"])
        d = copy.deepcopy(FORMS["brake"])
        d["kadam"][0]["jeet"]["hi"] = "{d9} m"
        self.assertIn("kadam rakho: jeet: hi: no number is named 'd9'", kd.problems(d))
        d = copy.deepcopy(FORMS["brake"])
        del d["kadam"][0]["lakshya"]["chhoot"]
        self.assertEqual(kd.problems(d), ["kadam 1: lakshya: chhoot is missing"])

    def test_a_thing_drawn_for_a_game_is_not_offered_to_a_film(self):
        self.assertIn("roz.deewar", vastu.cards())
        self.assertNotIn("roz.deewar", vastu.film_cards())
        self.assertNotIn("roz.", vastu.catalogue())
        self.assertIn("naap.graph", vastu.catalogue())

    def test_the_words_are_a_students_own(self):
        d = copy.deepcopy(FORMS["chai"])
        d["kadam"][1]["jeet"]["hi"] = "Haan. Rekha neeche mudti hai."
        self.assertTrue(any("'Rekha': say line" in x for x in kd.problems(d)))

    def test_the_engine_knows_no_world_by_name(self):
        said = " ".join((ROOT / p).read_text(encoding="utf-8").lower() for p in ("bie/brain/khel/khel_duniya.js", "bie/brain/khel/khel_duniya.html"))
        code = re.sub(r'"""[\s\S]*?"""', "", (ROOT / "bie/brain/khel_duniya.py").read_text(encoding="utf-8")).lower()
        for word in ("brake", "gaadi", "deewar", "chai", "dukaan", "speed", "temperature", "munafa", "price"):
            self.assertNotRegex(said, rf"\b{word}\b")
            self.assertNotRegex(re.sub(r"#.*", "", code), rf"\b{word}\b")


@unittest.skipUnless(shutil.which("node"), "node is not installed here")
class InTheBrowser(unittest.TestCase):
    """The page runs the world itself: its answer is Python's."""

    @classmethod
    def setUpClass(cls):
        rng, asks = random.Random(11), []
        for d, k in KADAM:
            specs, fixed = kd.ank_of(d, k)
            for _ in range(20):
                maan = kd.maan_of(d, k, {n: rng.choice(kd._values(x)) for n, x in specs.items() if n not in fixed})
                lo, hi = kd.pahunch(k, maan, d)
                asks.append({"f": d["id"], "k": k["id"], "maan": maan, "hand": lo + (hi - lo) * rng.random()})
        cls.asks = asks
        js = kd.engine_js() + (ROOT / "bie/brain/khel/khel_duniya.js").read_text(encoding="utf-8")
        run = ("const F=" + json.dumps(FORMS) + ",A=" + json.dumps(asks) + ";console.log(JSON.stringify(A.map(a=>{const d=F[a.f],k=d.kadam.find(x=>x.id===a.k),N=Duniya.natija(d,k,a.maan,a.hand);"
               "return {kami:N.kami,jeet:N.jeet,T:N.run.T,ant:N.run.ant,beech:Duniya.pal(d,N.run,N.run.T*.4),rekha:Duniya.rekhaen(d,k,a.maan,(k.soch||[])[0])}})))")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x.js"
            path.write_text("const module = undefined;\n" + js.replace("if (typeof module !== 'undefined') module.exports = Duniya;", "") + run, encoding="utf-8")
            got = subprocess.run(["node", str(path)], capture_output=True, text=True, timeout=120)
        if got.returncode:
            raise AssertionError(got.stderr[:800])
        cls.got = json.loads(got.stdout)

    def same(self, a, b, what):
        self.assertTrue(math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-8), f"{what}: {a} and {b}")

    def test_both_engines_give_one_run(self):
        for ask, js in zip(self.asks, self.got):
            d, k = next((d, k) for d, k in KADAM if (d["id"], k["id"]) == (ask["f"], ask["k"]))
            py = kd.natija(d, k, ask["maan"], ask["hand"])
            self.assertEqual(py["jeet"], js["jeet"])
            self.same(py["kami"], js["kami"], "kami")
            self.same(py["run"]["T"], js["T"], "T")
            for n, v in py["run"]["ant"].items():
                self.same(v, js["ant"][n], n)
            for n, v in kd.pal(d, py["run"], py["run"]["T"] * 0.4).items():
                self.same(v, js["beech"][n], n)

    def test_both_draw_one_graph(self):
        seen = 0
        for ask, js in list(zip(self.asks, self.got))[::7]:
            d, k = next((d, k) for d, k in KADAM if (d["id"], k["id"]) == (ask["f"], ask["k"]))
            for name, line in kd.rekhaen(d, k, ask["maan"], k["soch"][0]).items():
                for a, b in zip(line, js["rekha"][name]):
                    for x, y in zip(a, b):
                        self.same(x, y, name)
                        seen += 1
        self.assertGreater(seen, 100)


class ThePage(unittest.TestCase):
    def test_a_finger_plays_it_to_the_end(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("playwright is not installed here")
        d = copy.deepcopy(FORMS["brake"])
        d["kadam"] = d["kadam"][1:]
        with tempfile.TemporaryDirectory() as tmp:
            page_file = Path(tmp) / "khel.html"
            kd.page([d], page_file, n=6)
            self.assertNotIn("/*__", page_file.read_text(encoding="utf-8"))
            with sync_playwright() as p:
                try:
                    browser = p.chromium.launch()
                except Exception as exc:
                    raise unittest.SkipTest(f"no browser here: {exc}")
                page = browser.new_page(viewport={"width": 844, "height": 390})
                faults, asked = [], []
                page.on("pageerror", lambda e: faults.append(str(e)))
                page.on("request", lambda r: asked.append(r.url) if not r.url.startswith(("file:", "data:")) and "fonts.g" not in r.url else None)
                page.goto(page_file.as_uri())
                grip = "() => { const g = document.querySelector('.pakad circle:nth-child(3)').getBoundingClientRect(); return [g.x + g.width / 2, g.y + g.height / 2]; }"

                def drag(to):
                    x, y = page.evaluate(grip)
                    there = page.evaluate("v => { const was = KHEL.state().hand; KHEL.rakho(v); const g = document.querySelector('.pakad circle:nth-child(3)').getBoundingClientRect(); KHEL.rakho(was); return [g.x + g.width / 2, g.y + g.height / 2]; }", to)
                    page.mouse.move(x, y)
                    page.mouse.down()
                    page.mouse.move((x + there[0]) / 2, (y + there[1]) / 2)
                    page.mouse.move(*there)
                    page.mouse.up()
                    page.click("#chalao")
                    page.wait_for_function("() => KHEL.state().phase === 'dekho'")
                    return page.evaluate("() => KHEL.log[KHEL.log.length - 1]")
                now = page.evaluate("() => KHEL.state().sthiti")
                self.assertEqual((drag(now["soch"]["seedha"])["kya"], page.evaluate("() => KHEL.log[0].soch")), ("soch", "seedha"))
                self.assertIn("soch", page.get_attribute("#bol", "class"))
                self.assertEqual(drag(now["hal"]["beech"])["kya"], "jeet")
                page.click("#nayi")
                self.assertNotEqual(page.evaluate("() => KHEL.state().sthiti.maan"), now["maan"])
                self.assertEqual((faults, asked), ([], []))
                browser.close()


if __name__ == "__main__":
    unittest.main()
