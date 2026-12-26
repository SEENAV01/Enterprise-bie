"""The thing cards (bie/brain/vastu.py): one card, any state its card allows, by code, with no new picture."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import vastu  # noqa: E402

LIMIT = {"tasveer": "neela", "cheezein": [
    {"naam": "number line", "card": "naap.rekha", "x": 50, "y": 36, "maan": {"se": 3.8, "tak": 3.95, "kadam": 0.01, "naam": "Δx/Δt (m/s)"}},
    {"naam": "Limit ka nishaan", "card": "naap.nishan", "par": "number line", "maan": {"maan": 3.84, "naam": "limit"}},
    {"naam": "Ratio ka bindu", "card": "naap.bindu", "par": "number line", "maan": {"maan": 3.92}},
    {"naam": "samay ki line", "card": "naap.rekha", "x": 50, "y": 74, "maan": {"se": 0, "tak": 1.2, "kadam": 0.2, "naam": "samay (s)"}},
    {"naam": "Δt patti", "card": "naap.patti", "par": "samay ki line", "maan": {"lambai": 1, "naam": "Δt", "ikai": "s"}}]}


class TheSmallLanguage(unittest.TestCase):
    def test_it_works_out_numbers_and_refuses_the_rest(self):
        for text, want in (("-2 * 3 + (4 - 1) / 2", -4.5), ("agar(a < 3, 1, 2)", 1), ("1 / 0", 0), ("mod(7, 5)", 2),
                           ("2 - -1", 3), ("clamp(9, 0, 4)", 4), ("10 - 4 - 3", 3), ("round(2.5)", 3)):
            self.assertAlmostEqual(vastu.value(text, {"a": 2}), want, places=9, msg=text)
        for bad in ("__import__('os')", "a.b", "b + 1", "open(1)", "(1", "1 2", ""):
            with self.assertRaises(vastu.VastuError, msg=bad):
                vastu.value(bad, {"a": 2})

    def test_words_carry_their_numbers(self):
        env = {"naam": "Δt", "v": 0.1000001, "w": -3.92}
        self.assertEqual(vastu.words("{naam} = {v|~4} s", env), "Δt = 0.1 s")
        self.assertEqual(vastu.words("{w|2} {w|~1}", env), "−3.92 −3.9")


class TheCards(unittest.TestCase):
    def test_every_card_draws_at_every_limit(self):
        self.assertIn("naap.rekha", vastu.cards())
        for card in vastu.cards().values():
            self.assertEqual(vastu.card_problems(card), [], card["id"])

    def test_a_card_that_cannot_be_drawn_is_named(self):
        good = vastu.cards()["naap.bindu"]
        self.assertTrue(vastu.card_problems(dict(good, banao=[{"circle": ["x", "y", "nahi_hai"]}])))
        self.assertTrue(vastu.card_problems(dict(good, maan={"maan": {"type": "number"}})))
        self.assertTrue(vastu.card_problems(dict(good, banao=[{"image": "x"}])))

    def test_no_engine_code_knows_a_card(self):
        """Astra's first engine asked "is it card 2?" in 29 places, so a fifth card needed new code (26 December 2026)."""
        player = (ROOT / "bie/brain/studio_player.html").read_text(encoding="utf-8")
        for text in (player, (ROOT / "bie/brain/vastu.py").read_text(encoding="utf-8").split('"""', 2)[2]):
            for card in vastu.cards():
                self.assertNotIn(card, text)

    def test_a_property_outside_the_card_is_refused_with_the_reason(self):
        w = vastu.things(LIMIT)
        for maan, says in (({"rang": "neon"}, "colour"), ({"lambai": -1}, "outside"), ({"udna": 1}, "no property"),
                           ({"lambai": "chhota"}, "number")):
            with self.assertRaises(vastu.VastuError) as got:
                vastu.change(w, "Δt patti", maan)
            self.assertIn(says, str(got.exception))
        with self.assertRaises(vastu.VastuError) as got:
            vastu.state(dict(vastu.cards()["naap.patti"], nayi_tasveer=["andar se"]), "andar se")
        self.assertIn("HOLD", str(got.exception))


class AWorldOfThings(unittest.TestCase):
    def test_a_value_is_a_place(self):
        """The dot's place, the ring's place and the tick 3.84 are one, by the number and not by an eye on a picture."""
        w = vastu.things(LIMIT)
        self.assertEqual(vastu.spot(w, "number line: 3.84")[0], vastu.spot(w, "Limit ka nishaan: neeche")[0])
        vastu.change(w, "Ratio ka bindu", {"maan": 3.84})
        self.assertEqual(vastu.spot(w, "Ratio ka bindu"), vastu.spot(w, "number line: 3.84"))
        self.assertEqual(vastu.spot(w, "koi aur"), [])

    def test_the_bar_shrinks_and_stays_seen(self):
        """2.2b's L20 ("Δt ko zero mat banao, bas zero ki taraf le jao"): the painted bar could only fade."""
        w = vastu.things(LIMIT)
        seen = []
        for long in (1, 0.1, 0.01, 0.001):
            vastu.change(w, "Δt patti", {"lambai": long})
            bar = [g for g in vastu.draw(w["Δt patti"]["card"], w["Δt patti"]["maan"], vastu._chain(w, w["Δt patti"])[3])
                   if g["kind"] == "rect"][0]
            seen.append(bar["at"][2])
        self.assertEqual(seen, sorted(seen, reverse=True))
        self.assertGreater(seen[-1], 0.1)
        # and the camera's zoom is the line's own: 0 to 0.12 s, and the same bar is long again
        vastu.change(w, "Δt patti", {"lambai": 0.1})
        vastu.change(w, "samay ki line", {"tak": 0.12, "kadam": 0.02})
        self.assertAlmostEqual(vastu.spot(w, "Δt patti: sira")[0], 12 + 76 * 0.1 / 0.12, places=1)

    def test_a_wrong_world_is_refused(self):
        one = LIMIT["cheezein"]
        for spec, says in (([], "1 to"), ([dict(one[1])], "not a thing before it"), ([dict(one[0], card="naap.nahi")], "HOLD"),
                           ([dict(one[0]), dict(one[0])], "its own naam"), ([dict(one[4], par="")], "stands on a scale"),
                           ([dict(one[0]), dict(one[2]), dict(one[4], par="Ratio ka bindu")], "nothing can stand")):
            with self.assertRaises(vastu.VastuError) as got:
                vastu.things({"cheezein": spec})
            self.assertIn(says, str(got.exception))

    def test_a_drawing_that_leaves_the_picture_is_named(self):
        w = vastu.things({"cheezein": [dict(LIMIT["cheezein"][0], x=80)]})
        self.assertEqual(vastu.outside(w), ["number line"])
        self.assertEqual(vastu.outside(vastu.things(LIMIT)), [])

    def test_two_words_on_one_place_are_named(self):
        w = vastu.things(LIMIT)
        self.assertEqual(vastu.crowded(w), [])
        vastu.change(w, "Limit ka nishaan", {"lamba": 2})
        vastu.change(w, "Ratio ka bindu", {"maan": 3.8402})
        self.assertTrue(vastu.crowded(w))
        vastu.change(w, "Ratio ka bindu", {"ank_neeche": 1})
        self.assertEqual(vastu.crowded(w), [])


def film_of(world: dict, lines: list) -> dict:
    """A small film of one world of things: lines are the changes of each sentence."""
    s = [{"roman": f"Yeh line number {n} hai.", "voice": f"यह लाइन {n} है।", "pins": [], "arrows": [], "effects": [], "focus": [],
          "zoom": {"x": 50, "y": 50, "scale": 1}, "moves": [], "grows": [], "fuses": [], "reacts": [], "cycles": [], "acts": [],
          "step": 0, "count": {"x": 50, "y": 86, "groups": [], "then": []}, "teaches": [], "beyond": "", "part": "concept",
          "real_time": "", "to_step": -1, "words": [], "sketch": [], "unsketch": [], "board": {"add": [], "lit": ""},
          "sounds": [], "voices": [], "badlo": x} for n, x in enumerate(lines, 1)]
    return {"title": "Limit", "look": "", "shots": [{"id": "S1", "title": "Limit ki patti", "key": "Limit", "covers": [0],
            "place": "Limit ki patti", "aside": False, "visual": {"type": "cutaway", "image_prompt": "", "svg": "", "library": "",
            "same_as": "", "turn": 0, "scene3d": "", "parts": [], "steps": []}, "dive": {"x": -1, "y": -1}, "enter": "",
            "mood": "", "sentences": s, "vastu": vastu.for_player(world)}]}


class OnTheScreen(unittest.TestCase):
    """The player's engine in a real browser: the same numbers as Python's, and the change seen."""

    @classmethod
    def setUpClass(cls):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("playwright is not installed here")
        import film_build
        cls.dir = tempfile.TemporaryDirectory()
        base = Path(cls.dir.name)
        vastu.plate(LIMIT["tasveer"]).save(base / "plate.jpg", quality=90)
        film = film_of(LIMIT, [[], [{"thing": "Δt patti", "maan": {"lambai": 0.1}, "on": "", "ms": 600}],
                               [{"thing": "Ratio ka bindu", "maan": {"maan": 3.86}, "on": "", "ms": 600}]])
        (base / "film.json").write_text(json.dumps(film, ensure_ascii=False), encoding="utf-8")
        (base / "spec.json").write_text(json.dumps({"film": "film.json", "out": "out", "cache": "cache",
                                                    "pictures": {"S1": "plate.jpg"}}), encoding="utf-8")
        report = film_build.build(base / "spec.json")
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch()
        cls.tab = cls.browser.new_page(viewport={"width": 1280, "height": 900})
        cls.errors = []
        cls.tab.on("pageerror", lambda e: cls.errors.append(str(e)))
        cls.tab.goto(Path(report["page"]).as_uri())
        cls.tab.wait_for_timeout(500)

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "browser"):
            cls.browser.close()
            cls.pw.stop()
            cls.dir.cleanup()

    def test_both_engines_give_one_answer(self):
        cases = []
        for card in vastu.cards().values():
            base = vastu.defaults(card)
            for name, spec in [("", {})] + list(card.get("maan", {}).items()):
                for v in ([None] if not name else [spec.get("min"), spec.get("max"), spec.get("default")] if spec["type"] == "number"
                          else ["Δt"] if spec["type"] == "text" else []):
                    props = dict(base, **({name: v} if v is not None and name else {}))
                    cases.append({"card": {k: card.get(k) for k in ("banao", "hisaab", "naksha")}, "props": props, "id": card["id"], "of": name})
        got = self.tab.evaluate("""cs=>cs.map(c=>{const up={X:v=>v*2-7,Y:v=>-v};const e=thEnv(c.card,c.props,up,1.25,0);return thDraw(c.card,e);})""", cases)
        up = {"X": lambda v: v * 2 - 7, "Y": lambda v: -v}
        self.assertGreater(len(cases), 30)
        for case, theirs in zip(cases, got):
            ours = vastu.draw(vastu.cards()[case["id"]], case["props"], up, t=1.25)
            self.assertEqual(len(ours), len(theirs), case["id"] + " " + case["of"])
            for a, b in zip(ours, theirs):
                self.assertEqual((a["kind"], a["rang"], a.get("text")), (b["kind"], b["rang"], b.get("text")))
                for x, y in zip(a["at"], b["at"]):
                    self.assertAlmostEqual(x, y, delta=1e-6 * max(1, abs(x)), msg=case["id"] + " " + case["of"])
        self.assertEqual(self.errors, [])

    def test_the_bar_shrinks_on_the_screen_while_the_line_is_said(self):
        self.tab.evaluate("()=>{show(0,0);}")
        wide = lambda: self.tab.evaluate("()=>document.querySelector('g.things g[data-naam=\"Δt patti\"] rect').getBoundingClientRect().width")
        first = wide()
        self.tab.evaluate("()=>sentence(1)")
        self.tab.wait_for_timeout(600)
        during = wide()
        self.tab.wait_for_timeout(1400)
        last = wide()
        self.assertGreater(first, during)
        self.assertGreater(during, last)
        self.assertAlmostEqual(last / first, 0.1, delta=0.02)
        said = self.tab.evaluate("()=>[...document.querySelectorAll('text.vtx')].map(e=>e.textContent)")
        self.assertIn("Δt = 0.1 s", said)
        self.assertEqual(self.errors, [])

    def test_a_jump_into_the_shot_keeps_what_changed_before(self):
        self.tab.evaluate("()=>show(0,2)")
        self.tab.wait_for_timeout(1800)
        said = self.tab.evaluate("()=>[...document.querySelectorAll('text.vtx')].map(e=>e.textContent)")
        self.assertIn("Δt = 0.1 s", said)
        self.assertIn("3.86", said)


if __name__ == "__main__":
    unittest.main()
