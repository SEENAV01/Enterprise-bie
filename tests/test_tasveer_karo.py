"""The fixed form on a painted picture (bie/brain/tasveer_karo.py), and the lines that told nothing shown anew (bie/brain/sudhaar.py). A well, a field and a salt pan of our own; no lesson of BIE's."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools"), str(ROOT / "tests")]

import film_build  # noqa: E402
import vm_claude_film  # noqa: E402
from bie.brain import chhaya_film, studio_film, sudhaar, tasveer_karo as tk  # noqa: E402

KOSH = [{"naam": "Paani", "scale": "anu", "smiles": "O", "sutra": "H2O"}, {"naam": "CO₂", "scale": "anu", "smiles": "O=C=O", "sutra": "CO2"}, {"naam": "Namak ke daane", "scale": "anu", "rang": "safed"},
        {"naam": "Kuan", "scale": "roz", "asli_shakal": "eent ka kuan"}, {"naam": "Roshni", "scale": "roz"}]
GOL = [[50, 30], [60, 33], [64, 45], [60, 57], [50, 60], [40, 57], [36, 45], [40, 33]]
TOOTA = [[50, 30], [51, 44], [64, 45], [51, 46], [50, 60], [49, 46], [36, 45], [49, 44]]
JAGAH = {"Khet": {"picture": "khet-1", "type": "photo", "at": {"Kuan": [20, 60], "Khet ki mitti": [50, 45], "Aasmaan": [60, 8], "Mendh": [80, 60], "Phata": [50, 45]},
                  "areas": {"Khet ki mitti": {"poly": GOL, "box": [36, 30, 64, 60], "share": 6.0}, "Phata": {"poly": TOOTA, "box": [36, 30, 64, 60], "share": 2.0}}}}


def likha(rows, jagah=None, texts=None, flips=None):
    """The lines of a form through the writer: (the film, its sentences in order, the report)."""
    full = [dict({"kaam": ["samjhaana"], "shape": "kram", "kriya": "dikhna", "shabd": "", "raasta": "", "badlaav": "", "dekhna": "", "cheezein": [], "duniya": "Khet"}, n=i, **r) for i, r in enumerate(rows, 1)]
    chhaya = {"duniya": [{"naam": "Khet", "scale": "roz"}], "vastu_kosh": KOSH, "lines": full}
    lines = [{"roman": t} for t in (texts or ["Mitti mein paani kam ho jaata hai."] * len(rows))]
    film, report = chhaya_film.write(chhaya, tk.jodo_jagah({"worlds": JAGAH}, jagah), lines, flips=flips)
    return film, [s for sh in film["shots"] for s in sh["sentences"]], report


def jaancho(karo, jagah=None, text="Mitti mein paani kam ho jaata hai.", states=None):
    chhaya = {"duniya": [{"naam": "Khet"}], "vastu_kosh": KOSH, "lines": [{"n": 1, "duniya": "Khet"}]}
    return chhaya_film.karo_problems({"jagah": jagah or {}, "lines": {"1": karo}}, {"worlds": JAGAH}, chhaya, [{"roman": text}], sirf={1}, haalatein={"Khet": states or []})


class WhatStandsInNumbers(unittest.TestCase):
    def test_five_stand_there_and_on_the_word_four_go(self):
        _, s, _ = likha([{"karo": [{"ginti": "Paani", "par": "Khet ki mitti", "pehle": 5, "kitne": 1, "jaaye": "Aasmaan", "shabd": "kam"}]}, {"dekhna": "khet"}])
        d = s[0]["dher"][0]
        self.assertEqual((d["what"], d["pehle"], d["kitne"], len(d["spots"]), d["on"], d["jaaye"]), ("drop", 5, 1, 5, "kam", [60.0, 8.0]))
        self.assertTrue(all(chhaya_film.in_poly(GOL, q) for q in d["spots"]))                  # inside the place that is named, and not round a point of it
        near = min(((a[0] - b[0]) ** 2 + ((a[1] - b[1]) * .5625) ** 2) ** .5 for i, a in enumerate(d["spots"]) for b in d["spots"][:i])
        self.assertGreater(near, 3.0)                                                          # each to be told from the next
        self.assertNotIn("dher", s[1])                                                         # it goes with its line
        self.assertTrue(studio_film._shows_motion({}, s[0]))

    def test_what_stays_stands_there_on_the_next_line_as_it_was_left(self):
        _, s, _ = likha([{"karo": [{"ginti": "Paani", "par": "Khet ki mitti", "pehle": 2, "kitne": 6, "rahe": 1}]}, {"dekhna": "khet"}, {"karo": [{"ginti": "Paani", "par": "Khet ki mitti", "pehle": 6, "kitne": 0}]}, {}])
        self.assertEqual([(d["pehle"], d["kitne"]) for x in s for d in x.get("dher") or []], [(2, 6), (6, 6), (6, 0)])
        self.assertEqual(s[1]["dher"][0]["on"], "")

    def test_a_painted_thing_is_taken_away_on_its_word_and_put_back(self):
        from unittest import mock
        with mock.patch.dict(JAGAH["Khet"], {"parts": [{"id": "ghada", "name": "Ghada", "looks": "a clay pot", "box": [70, 50, 80, 66]}]}):
            self.assertEqual(jaancho([{"hatao": "Ghada"}]), [])
            self.assertIn("no cut part", jaancho([{"hatao": "Kuan"}])[0])
            _, s, _ = likha([{"karo": [{"hatao": "Ghada", "shabd": "kam"}]}, {"karo": [{"laao": "Ghada", "shabd": "Mitti"}]}])
        acts = [a for x in s for a in x["acts"]]
        self.assertEqual([(a["part"], a["do"], a["on"]) for a in acts], [("ghada", "leave", "kam"), ("ghada", "arrive", "Mitti")])
        self.assertLess(acts[0]["toward"][1], 58)                                             # it is lifted as it goes
        timed = studio_film.act_times(acts[:1], {"ghada": "Ghada"}, "Mitti mein paani bahut hi dheere dheere kam ho jaata hai.", 6.0)[0]
        self.assertGreater(timed["at"], 3.0)                                                  # on the word that the form gives, though the line never names the pot
        self.assertNotIn("on", timed)

    def test_a_small_thing_without_a_drawing_is_a_bead_in_its_colour_and_a_well_is_none(self):
        _, s, _ = likha([{"karo": [{"ginti": "Namak ke daane", "par": "Khet ki mitti", "kitne": 9, "chaal": ["tez", "ruka"], "chamak": 1}]}])
        d = s[0]["dher"][0]
        self.assertEqual((d["what"], d["colour"], d["chaal"], d["chamak"], d["pehle"]), ("daana", "white", [tk.CHAAL["tez"], 0.0], 1, 9))
        self.assertTrue(any("nothing that BIE draws" in x for x in jaancho([{"ginti": "Kuan", "par": "Khet ki mitti", "kitne": 3}])))

    def test_the_page_shows_them_become_fewer(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed")
        from test_dream_film import PLAYER, shot
        row = {"id": "a", "what": "dot", "colour": "gold", "spots": [[30 + 8 * i, 40] for i in range(5)], "pehle": 5, "kitne": 2, "size": 1.4, "chaal": [0, 0], "at": 1.0}
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "film.html"
            page.write_text(studio_film.html({"shots": [shot()]}, PLAYER), encoding="utf-8")
            try:
                with sync_playwright() as play:
                    browser = play.chromium.launch()
                    tab = browser.new_page(viewport={"width": 1280, "height": 720})
                    tab.goto(page.as_uri())
                    seen = tab.evaluate("""d => { if (!wsvg) worldLayers(); const t0 = 1000, n = t => { dherStep(t0 + t * 1000); return DHER[0] ? DHER[0].items.filter(g => +g.getAttribute('opacity') > .5).length : 0; };
                        dherGo([d], t0); const out = [n(.5), n(1.3), n(4)]; dherGo([], t0 + 5000); return [...out, DHER.length]; }""", row)
                    browser.close()
            except Exception as exc:                                                           # no browser here
                self.skipTest(f"no browser: {type(exc).__name__}")
        self.assertEqual((seen[0], seen[2], seen[3]), (5, 2, 0))


class WhatGoesAndWhatBecomesOfIt(unittest.TestCase):
    def test_it_is_turned_back_stuck_used_up_or_it_stays(self):
        karo = lambda phir, **k: [{"chale": "CO₂", "se": "Aasmaan", "tak": "Khet ki mitti", "phir": phir, "shabd": "paani", **k}]
        ways = {phir: likha([{"karo": karo(phir, kitne=3)}])[1][0]["moves"] for phir in tk.PHIR}
        self.assertEqual({p: (len(m), m[0]["count"], m[0].get("how"), m[0].get("till")) for p, m in ways.items()}, {"rahe": (3, 1, None, 0), "laute": (1, 3, "rok", None), "atke": (3, 1, "atak", 0), "ghul": (1, 3, "ghul", None)})
        self.assertEqual([m["der"] for m in ways["rahe"]], [0.0, .28, .56])
        self.assertEqual(ways["laute"][0]["points"], [[60.0, 8.0], [51.9, 37.8]])      # up to the place, and not into it
        _, s, _ = likha([{"karo": karo("rahe", rahe=1)}])
        self.assertNotIn("till", s[0]["moves"][0])

    def test_each_sets_out_on_the_word_that_the_form_gives(self):
        text = "Mitti mein paani kam ho jaata hai."
        said = studio_film.word_times({"moves": [{"what": "CO2", "on": "kam"}, {"what": "CO2", "on": "kam", "der": .5}, {"what": "H2O"}]}, text, 6.0)["moves"]
        self.assertAlmostEqual(said[1]["at"] - said[0]["at"], .5, places=2)
        self.assertGreater(said[0]["at"], said[2]["at"])                                       # "kam" comes after "paani"
        self.assertFalse([m for m in said if "on" in m or "der" in m])

    def test_light_goes_as_rays_side_by_side(self):
        _, s, _ = likha([{"karo": [{"chale": "Roshni", "se": "Aasmaan", "tak": "Khet ki mitti", "kitne": 4}]}])
        rays = [x for x in s[0]["sketch"] if x["kind"] == "arrow"]
        self.assertEqual((len(rays), s[0]["moves"]), (4, []))
        ends = [x["points"][1] for x in rays]
        self.assertTrue(all(((a[0] - b[0]) ** 2 + ((a[1] - b[1]) * .5625) ** 2) ** .5 > 2 for a, b in zip(ends, ends[1:])))

    def test_things_become_others_where_the_form_says_and_nobody_makes_up_where_they_came_from(self):
        _, s, _ = likha([{"karo": [{"badle": ["Paani", "Paani"], "ban": ["O₂", "H⁺", "H⁺", "H⁺", "H⁺"], "par": "Mendh", "shabd": "paani"}]}])
        r = s[0]["reacts"][0]
        self.assertEqual(r["at"], [80.0, 60.0])
        self.assertEqual(sum(i["what"] == "H2O" for i in r["inputs"]), 2)
        self.assertEqual(sum(o.get("n") or 1 for o in r["outputs"] if o["what"] == "H+"), 4)   # drawn once, it says how many it is
        self.assertFalse([i for i in r["inputs"] if i["came"]])

    def test_what_presses_is_arrows_from_its_middle_to_its_wall(self):
        for disha, bahar in (("bahar", True), ("andar", False)):
            _, s, _ = likha([{"karo": [{"dabaav": "Khet ki mitti", "disha": disha, "zor": 2}]}])
            far = lambda q: ((q[0] - 50) ** 2 + (q[1] - 45) ** 2) ** .5
            self.assertEqual(len(s[0]["sketch"]), tk.TEER)
            self.assertTrue(all((far(x["points"][1]) > far(x["points"][0])) == bahar for x in s[0]["sketch"]))
        self.assertTrue(any("no outline" in x for x in jaancho([{"dabaav": "Kuan"}])))


class TheThingThatIsMeant(unittest.TestCase):
    def test_its_outline_is_lit_and_a_ragged_scrap_is_not(self):
        kind = lambda naam, jagah=None: likha([{"karo": [{"chamke": naam}]}], jagah)[1][0]["sketch"][0]
        self.assertEqual((kind("Khet ki mitti")["kind"], kind("Phata")["kind"], kind("Kuan")["kind"]), ("area", "ring", "ring"))
        mine = kind("dono kyaari", {"Khet": {"dono kyaari": {"at": [30, 40], "ghera": [12, 9]}}})
        self.assertEqual((mine["kind"], len(mine["points"])), ("area", tk.GHERE))
        xs, ys = zip(*mine["points"])
        self.assertEqual((min(xs), max(xs), round(max(ys))), (18.0, 42.0, 49))

    def test_a_place_that_the_form_gives_is_found_by_the_form_alone(self):
        maps = tk.jodo_jagah({"worlds": JAGAH}, {"Khet": {"dono kyaari": {"at": [30, 40]}}})
        self.assertEqual((maps["worlds"]["Khet"]["at"], chhaya_film.karo_point(maps["worlds"]["Khet"], "dono kyaari")), (JAGAH["Khet"]["at"], [30.0, 40.0]))
        self.assertNotIn("apni", JAGAH["Khet"])

    def test_what_an_earlier_line_wrote_and_named_is_gone(self):
        _, s, _ = likha([{"kaam": ["naya shabd"], "dekhna": "bade shabd: MITTI; mitti par label 'paani'", "cheezein": ["Khet ki mitti"]}, {"karo": [{"chamke": "Kuan"}]}, {"karo": [{"bada": "MITTI"}]}, {}])
        big = [w["text"] for w in s[0]["words"] if w["do"] == "show"]
        for text in big:
            self.assertIn((text, "gone"), [(w["text"], w["do"]) for w in s[1]["words"]])
        wrote = {x["id"] for x in s[0]["sketch"] if x["kind"] == "text"}
        self.assertLessEqual(wrote, {u["id"] for x in s[1:2] for u in x["unsketch"]} | {i for i in wrote if not i})
        self.assertTrue(s[1]["likhi"] and s[1]["hush"])
        self.assertTrue(all({"on", "x", "y"} <= set(q) for x in s for q in x.get("names") or []))
        self.assertTrue(s[1].get("names"))                                        # where the camera may go while a word is waited for
        self.assertIn(("MITTI", "gone"), [(w["text"], w["do"]) for w in s[3]["words"]])          # a large word of the form's goes with its line, though the next is none of the form's

    def test_arrows_say_how_much_goes_that_way_and_words_can_be_struck_out(self):
        karo = [{"teer": ["Kuan", "Khet ki mitti"], "mota": 3, "likho": "zyada"}, {"teer": ["Kuan", "Mendh"], "mota": 1, "kata": 1}, {"likho": "khaara paani", "par": "Mendh", "shabd": "paani", "kaata": "kam"}]
        self.assertEqual(jaancho(karo), [])                                                    # (an arrow with its words had been refused for two verbs)
        _, s, _ = likha([{"karo": karo}])
        by = {x["id"]: x for x in s[0]["sketch"]}
        self.assertEqual((by["karo1-0"]["mota"], by["karo1-0"]["text"], by["karo1-1"]["mota"], by["karo1-1~x"]["icon"], by["karo1-2~k"]["on"]), (3, "zyada", 1, "x", "kam"))

    def test_a_question_mark_goes_when_the_answer_comes(self):
        rows = [{"kaam": ["sawaal"], "kriya": "chamakna", "cheezein": ["Kuan"], "dekhna": "Kuan par '?'"}, {"kaam": ["jawab"], "cheezein": ["Kuan"]}, {}]
        _, s, _ = likha(rows, texts=["Ab paani kahan jaayega?", "Kuan mein jaata hai.", "Phir upar aata hai."])
        mark = [x["id"] for x in s[0]["sketch"] if x["text"] == "?"]
        self.assertEqual(len(mark), 1)
        self.assertIn(mark[0], [u["id"] for u in s[1]["unsketch"]])


class HowFast(unittest.TestCase):
    """"raftaar" (1 January 2027): a stream, or a making, that changes on the word."""

    def test_it_stands_in_the_line_with_its_way_and_its_two_speeds(self):
        karo = [{"raftaar": "CO₂", "se": "Aasmaan", "tak": "Khet ki mitti", "pehle": 3, "kitne": 0, "shabd": "kam"}]
        self.assertEqual(jaancho(karo), [])
        _, s, _ = likha([{"karo": karo}])
        r = s[0]["raftaar"][0]
        self.assertEqual((r["what"], r["pehle"], r["kitne"], r["on"], r["points"][0], r["points"][-1]), ("CO2", 3, 0, "kam", [60.0, 8.0], [50.0, 45.0]))
        self.assertTrue(studio_film._shows_motion({}, s[0]))

    def test_what_is_wrong_in_it_is_said(self):
        for e, said in (({"raftaar": "Kuan", "se": "Aasmaan", "tak": "Mendh", "pehle": 3, "kitne": 1}, "nothing that BIE draws"), ({"raftaar": "CO₂", "tak": "Mendh", "pehle": 3, "kitne": 1}, "needs se and tak"),
                        ({"raftaar": "CO₂", "se": "Aasmaan", "tak": "Mendh", "pehle": 2, "kitne": 2}, "two different"), ({"raftaar": "CO₂", "se": "Aasmaan", "tak": "Samundar", "pehle": 3, "kitne": 1}, "'Samundar' is not in the picture")):
            self.assertTrue(any(said in x for x in jaancho([e])), (e, jaancho([e])))

    def test_two_that_come_to_one_place_from_two_sides_stay_apart(self):
        _, s, _ = likha([{"karo": [{"chale": "CO₂", "se": "Aasmaan", "tak": "Khet ki mitti", "kitne": 1, "phir": "atke"}, {"chale": "Paani", "se": "Kuan", "tak": "Khet ki mitti", "kitne": 1, "phir": "rahe"}]}])
        a, b = [m["points"][-1] for m in s[0]["moves"]]
        self.assertGreater(((a[0] - b[0]) ** 2 + ((a[1] - b[1]) * .5625) ** 2) ** .5, 4.5)

    def test_an_outline_larger_than_the_cut_thing_is_not_its_own(self):
        for box, want in (([34, 28, 66, 62], True), ([47, 40, 53, 48], False)):
            world = {**JAGAH["Khet"], "parts": [{"id": "mitti", "name": "Khet ki mitti", "box": box}]}
            self.assertEqual(bool(tk.ghera_ka(world, "Khet ki mitti")), want)

    def test_an_outline_that_ran_over_three_named_things_is_not_lit(self):
        """A shut pore was lit as the whole leaf, with its guard cells, its air spaces and the other pores (11.10.4 b line 14)."""
        at = {"Ched": [50, 45], "Kuan": [45, 40], "Mendh": [55, 50], "Nal": [50, 52], "Khet ki mitti": [50, 45]}
        for by, name, want in (("grow", "Ched", False), ("sam", "Ched", True), ("grow", "Khet ki mitti", True)):
            world = {"at": at, "areas": {name: {"poly": GOL, "box": [36, 30, 64, 60], "share": 28.0, "by": by}}}
            self.assertEqual(bool(tk.ghera_ka(world, name)), want, (by, name))

    def test_a_surface_in_squares(self):
        _, s, _ = likha([{"karo": [{"chamke": "Khet ki mitti", "khane": 1, "shabd": "Mitti"}]}])
        self.assertEqual([(x["kind"], x.get("khane")) for x in s[0]["sketch"]], [("area", 1)])

    def test_the_player_sends_fewer_and_then_none(self):
        """On the page: how many are on their way before the word and after it, and that the sign of nothing more stands at the source."""
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("no browser here")
        page = studio_film.html({"shots": [], "kit": studio_film.kit_for([])}, (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
            (Path(tmp) / "f.html").write_text(page, encoding="utf-8")
            tab = p.chromium.launch().new_page()
            tab.goto((Path(tmp) / "f.html").as_uri())
            seen = tab.evaluate("""() => { if (!wsvg) worldLayers(); const t0 = 1000, n = t => { raftStep(t0 + t * 1000); return RAFT[0].items.filter(g => +g.getAttribute('opacity') > .3).length; };
                const sum = (a, b) => { let k = 0; for (let t = a; t < b; t += .1) k += n(t); return k; }, one = d => { raftGo([{id: 'r', what: 'drop', colour: 'blue', points: [[20, 20], [60, 40]], at: 4, size: 1, ...d}], t0); return [sum(0, 4), sum(7, 11), n(11) * 0 + (RAFT[0].band ? +RAFT[0].band.getAttribute('opacity') : -1)]; };
                const out = [one({pehle: 3, kitne: 1}), one({pehle: 3, kitne: 0}), one({pehle: 0, kitne: 2})]; raftGo([], t0); return [...out, RAFT.length]; }""")
        (a, b, c), (d, e, f), (g, h, _), left = seen
        self.assertGreater(a, 2.5 * b)
        self.assertGreater(b, 0)
        self.assertEqual((c, e, f, g, left), (-1, 0, 1, 0, 0))
        self.assertGreater(h, 0)


class TheDrawnStates(unittest.TestCase):
    def test_a_state_that_is_no_change_is_there_as_the_shot_begins(self):
        """11.10.4 b line 6: the plant stood wilted and grew firm at "paudhe par", in a line about the lack of water."""
        film, _, report = likha([{"karo": [{"haalat": "khet-3", "shabd": "kam", "jhat": 1}]}, {"karo": [{"haalat": "khet-1", "shabd": "kam"}]}])
        sid = film["shots"][0]["id"]
        got = tk.haalatein(film, report["haalat"], {}, {sid: "khet-1"}, {"1", "2"})
        self.assertEqual({k.split("|")[1]: [x[5:-4] for x in v] for k, v in got["lines"].items()}, {"0": ["3"], "1": ["3", "2", "1"]})

    STATES = ["khet-1", "khet-2", "khet-3", "khet-4"]

    def test_the_picture_goes_there_on_its_word_and_stays_so(self):
        film, _, report = likha([{"dekhna": "khet"}, {"karo": [{"haalat": "khet-3", "shabd": "kam"}]}, {}, {"karo": [{"haalat": "khet-2", "shabd": "Mitti"}, {"haalat": "khet-4", "shabd": "jaata"}]}, {}])
        sid = film["shots"][0]["id"]
        got = tk.haalatein(film, report["haalat"], {"lines": {f"{sid}|2": ["khet-1.png", "khet-2.png"]}, "trust": ["a|b"]}, {sid: "khet-1"}, {"2", "4"})
        way = {k.split("|")[1]: [x[5:-4] for x in v] for k, v in got["lines"].items()}
        self.assertEqual(way, {"1": ["1", "2", "3"], "2": ["3", "2", "1", "2"], "3": ["2", "3", "4"], "4": ["4"]})      # the plan's own change after it sets out from where the picture stands
        self.assertEqual((got["par"], got["trust"]), ({f"{sid}|1": "kam", f"{sid}|3": "jaata"}, ["a|b"]))

    def test_a_change_of_the_plan_comes_on_its_lines_word_too(self):
        film, _, _ = likha([{"dekhna": "khet"}, {}])
        sid = film["shots"][0]["id"]
        got = tk.shabd_par(film, {"lines": {f"{sid}|0": ["khet-1.png", "khet-2.png"], f"{sid}|1": ["khet-2.png"]}}, [{"n": 1, "shabd": "kam"}, {"n": 2, "shabd": "kam"}])
        self.assertEqual(got["par"], {f"{sid}|0": "kam"})
        book = film_build.flipbook(["a-1.png", "a-2.png", "a-3.png"], {("a-1", "a-2"): ["m.png"] * 4}, 6.0, lambda p, w: str(p), par=3.0)
        order = [book["frames"][i] for i in book["order"]]
        self.assertEqual((order.index("m.png"), order[-1], len(order)), (36, "a-3.png", 72))      # the first stands until the word, and the last to the line's end
        self.assertEqual(film_build.flipbook(["a-1.png"], {}, 2.0, lambda p, w: str(p), par=1.0)["order"], [0] * 24)

    def test_a_state_that_nobody_drew_is_refused(self):
        self.assertEqual(jaancho([{"haalat": "khet-3.png"}], states=self.STATES), [])
        self.assertTrue(any("no drawn state" in x for x in jaancho([{"haalat": "khet-7"}], states=self.STATES)))


class ItIsReadBeforeItIsDone(unittest.TestCase):
    def test_what_cannot_be_done_is_said(self):
        faults = [([{"ginti": "Paani", "kitne": 3}], "needs par"), ([{"ginti": "Paani", "par": "Khet ki mitti", "kitne": 40}], "0 to 12"), ([{"ginti": "Paani", "par": "Khet ki mitti", "pehle": 0, "kitne": 0}], "nothing is seen"),
                  ([{"chale": "CO₂", "se": "Aasmaan", "tak": "Kuan", "phir": "udd"}], "phir is one of"), ([{"chale": "CO₂", "se": "Samundar", "tak": "Kuan"}], "'Samundar' is not in the picture"), ([{"badle": ["Paani"], "ban": [], "par": "Kuan"}], "lists of one to ten"),
                  ([{"ginti": "Paani", "par": "Khet ki mitti", "kitne": 3, "chaal": "teekha"}], "chaal is"), ([{"likho": "x", "par": "Kuan", "kaata": "nahi"}], "does not say 'nahi'"), ([{"chamke": "Kuan", "ginti": "Paani"}], "one verb of")]
        for karo, said in faults:
            self.assertTrue(any(said in x for x in jaancho(karo)), (karo, jaancho(karo)))
        self.assertTrue(any("ghera is" in x for x in jaancho([{"chamke": "k"}], {"Khet": {"k": {"at": [3, 4], "ghera": [0, 90]}}})))
        self.assertTrue(any("not a world" in x for x in jaancho([{"chamke": "Kuan"}], {"Samundar": {}})))


class ShownAnew(unittest.TestCase):
    """One who hears nothing looked; what he did not understand goes to the maker, is shown anew, and the same eyes look again."""
    TEXTS = ["Mitti geeli hai.", "Mitti mein paani kam ho jaata hai.", "Paani kuan mein jaata hai.", "Phir khet sookh jaata hai."]
    DEKHA = {"dekha": {"1": {"dekha": "A wet field."}, "2": {"dekha": "A ring on a well."}, "3": {"dekha": "khada"}}, "lines": [{"n": 2, "haal": "ulta", "kyun": "I took the well for it."}, {"n": 3, "haal": "adhoora", "kyun": "Nothing moved."}]}
    FORM = {"schema": sudhaar.SCHEMA, "jagah": {"Khet": {"geela hissa": {"at": [50, 45], "ghera": [10, 8]}}},
            "lines": {"2": [{"ginti": "Paani", "par": "geela hissa", "pehle": 6, "kitne": 1, "shabd": "kam"}], "3": [{"chale": "Paani", "se": "Khet ki mitti", "tak": "Kuan", "shabd": "jaata"}]}}

    def setUp(self):
        self.work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.work, True)
        self.chhaya = {"duniya": [{"naam": "Khet", "scale": "roz"}], "vastu_kosh": KOSH, "lines": [{"n": i, "duniya": "Khet", "dekhna": "khet", "kaam": ["samjhaana"]} for i in range(1, 5)]}
        self.question = {"teacher_lines": [{"roman": t} for t in self.TEXTS]}
        self.film, _, _ = likha([{}] * 4, texts=self.TEXTS)
        for name, d in {"mook.json": self.DEKHA, "maps.json": {"worlds": JAGAH}, "english.json": {self.TEXTS[1]: "The water in the soil becomes less."}, "pal.json": {"2": [{"shabd": "kam", "dikhe": "mitti ka paani ghate"}]}}.items():
            (self.work / name).write_text(json.dumps(d), encoding="utf-8")
        (self.work / "pictures").mkdir()
        for k in (1, 2, 3, 4):
            (self.work / "pictures" / f"khet-{k}.png").write_bytes(b"x")

    def chalao(self, forms, baad, flips=b""):
        """The loop with a maker who writes ``forms`` one after the other, and eyes that see ``baad``: (what came of it, the messages, the films that were built: the lines of their form)."""
        said, bani, forms = [], [], list(forms)

        def baithak(name, task, sitting, folder=None, bahar=(), effort=""):
            said.append((name, task))
            (self.work / "sudhaar.json").write_text(json.dumps(forms.pop(0)), encoding="utf-8")
            return "s"

        def dobara(name):
            bani.append((name, sorted(json.loads((self.work / "karo.json").read_text())["lines"]) if (self.work / "karo.json").exists() else None))
            (self.work / "flips.json").write_bytes(b"changed")
            return baad if name else {}
        if flips:
            (self.work / "flips.json").write_bytes(flips)
        return vm_claude_film.phir_dikhao(self.work, self.chhaya, self.question, self.film, baithak, dobara), said, bani

    def test_the_message_holds_all_he_needs_and_only_the_lines_that_told_nothing_are_asked_for(self):
        out, said, bani = self.chalao([self.FORM], {"lines": []})
        task = said[0][1]
        for x in ("LIKHO \"Mitti mein paani kam", "1. \"Mitti geeli hai.\" · stays; seen: A wet field.", "I took the well for it.", "The water in the soil becomes less.", "mitti ka paani ghate", "khet-1, khet-2, khet-3, khet-4", "ginti:", "khet-3.png"):
            self.assertIn(x, task)
        self.assertNotIn("LIKHO \"Phir khet", task)
        self.assertNotIn("badlo:", task)
        self.assertEqual((out["maange"], out["likhi"], out["behtar"], out["wapas"], bani), ([2, 3], [2, 3], [2, 3], [], [("sudhaar", ["2", "3"])]))
        self.assertEqual((out["pehle"], out["baad"]), ({"sahi": 2, "adhoora": 1, "ulta": 1}, {"sahi": 4, "adhoora": 0, "ulta": 0}))
        self.assertIn("geela hissa", json.loads((self.work / "karo.json").read_text())["jagah"]["Khet"])

    def test_a_line_that_is_understood_less_is_put_back(self):
        out, _, bani = self.chalao([self.FORM], {"lines": [{"n": 3, "haal": "ulta", "kyun": "x"}, {"n": 4, "haal": "adhoora", "kyun": "x"}]}, flips=b'{"lines": {}}')
        self.assertEqual((out["behtar"], out["wapas"], out["aur"], bani), ([2], [3], [4], [("sudhaar", ["2", "3"]), ("", ["2"])]))

    def test_what_code_cannot_do_is_asked_for_once_more_and_then_left(self):
        bad = {**self.FORM, "lines": {**self.FORM["lines"], "3": [{"chale": "Paani", "se": "Khet ki mitti", "tak": "Samundar"}], "4": [{"chamke": "Kuan"}]}}
        out, said, bani = self.chalao([bad, bad], {"lines": [{"n": 3, "haal": "adhoora", "kyun": "x"}]})
        self.assertIn("'Samundar' is not in the picture", said[1][1])
        self.assertIn("line 4: it is not one of the lines asked for", said[1][1])
        self.assertEqual((len(said), out["likhi"], bani), (2, [2], [("sudhaar", ["2"])]))

    def test_the_film_stands_as_it_was_when_nobody_can_look_again_or_the_maker_stops(self):
        before = b'{"schema": "bie.karo/1", "duniya": {}, "lines": {"4": [{"chamke": "Kuan"}]}}'
        (self.work / "karo.json").write_bytes(before)
        out, _, bani = self.chalao([self.FORM], {})
        self.assertEqual((bani, (self.work / "karo.json").read_bytes()), ([("sudhaar", ["2", "3", "4"]), ("", ["4"])], before))
        self.assertIn("stands as it was", out["wapas"])
        out, _, _ = self.chalao([], {"lines": []})                                             # the maker gave nothing
        self.assertIn("error", out)
        self.assertEqual((self.work / "karo.json").read_bytes(), before)

    def test_a_world_that_code_plays_is_not_asked_for(self):
        for key in ("ghatna", "vastu", "patri"):
            film = json.loads(json.dumps(self.film))
            film["shots"][0][key] = {"x": 1}
            self.assertEqual(sudhaar.kaun(self.DEKHA, film), [])
        self.assertEqual(sudhaar.kaun(self.DEKHA, self.film), [2, 3])

    def test_a_film_that_goes_on_keeps_them_while_their_words_are_the_same(self):
        karo = {"duniya": {"Patti": {}}, "jagah": self.FORM["jagah"], "lines": {**self.FORM["lines"], "4": [{"badlo": "x"}]}}
        chhaya = {"lines": [*self.chhaya["lines"][:3], {"n": 4, "duniya": "Patti"}]}
        got = sudhaar.purani_lines(karo, chhaya, [3])
        self.assertEqual((sorted(got["lines"]), got["jagah"]), (["2"], self.FORM["jagah"]))
        self.assertEqual(sudhaar.purani_lines(karo, chhaya, [2])["jagah"], {"Khet": {}})             # the place that only that line had named goes with it



class WhatStandsInTheWay(unittest.TestCase):
    """11.10.4 b: a "?" lay on the glucose that it asks of (line 13), an arrow's head under three drops (line 6), and a ring round one of two guard cells."""
    def test_words_stand_over_what_stands_there_and_an_arrow_ends_before_it(self):
        s = {"dher": [{"what": "glucose", "size": 1.5, "kitne": 1, "spots": [[86, 34]]}, {"what": "drop", "size": 1.1, "kitne": 3, "spots": [[20, 20]]}]}
        self.assertGreater(tk.dher_ki_unchai(s, [86, 34]), 6)
        self.assertAlmostEqual(tk.dher_ki_unchai(s, [86, 40]), tk.dher_ki_unchai(s, [86, 34]) + 6)        # its place lies lower than it could stand
        self.assertEqual((tk.dher_ki_unchai(s, [20, 20]), tk.dher_ki_unchai(s, [50, 50])), (0.0, 0.0))
        self.assertTrue(7 < tk.dher_ki_bagal(s, [86, 34]) < 9)
        self.assertEqual(tk.dher_ki_bagal(s, [20, 20]), 0.0)
        self.assertEqual(tk.teer_ka_ant(s, [20, 60], [20, 20]), [20.0, 28.0])
        self.assertEqual(tk.teer_ka_ant(s, [20, 60], [50, 60]), [50, 60])

    def test_a_ring_holds_the_whole_of_what_it_points_at(self):
        world = {"at": {"Darwaze": [44, 45]}, "parts": [{"id": "d", "name": "Darwaze", "box": [38, 35, 62, 55]}, {"id": "m", "name": "Maidan", "box": [0, 40, 100, 100]}]}
        (x, y), r = tk.ghera_gol(world, "Darwaze")
        self.assertEqual((x, y), (50.0, 45.0))
        self.assertTrue(12 < r < 17)
        self.assertEqual((tk.ghera_gol(world, "Maidan"), tk.ghera_gol(world, "Naya")), ((), ()))


class WordsAndArrowsApart(unittest.TestCase):
    """What lay on each other in the third film of 11.10.4 b's rehearsal (2 January 2027), with a well and a field of our own."""
    def shabd(self, s):
        return {x["text"]: x["points"][0] for x in s["sketch"] if x["kind"] == "text"}

    def test_two_words_by_one_thing_stand_over_it_and_under_it(self):
        _, s, _ = likha([{"karo": [{"likho": "geeli mitti", "par": "Khet ki mitti", "shabd": "Mitti"}, {"ginti": "Paani", "par": "Khet ki mitti", "pehle": 4, "kitne": 4, "shabd": "paani"},
                                   {"likho": "paani kam", "par": "Khet ki mitti", "shabd": "kam"}]}])
        w, spots = self.shabd(s[0]), [q for d in s[0]["dher"] for q in d["spots"]]
        up, low = sorted(w.values(), key=lambda q: q[1])
        self.assertGreater(low[1] - up[1], 5.4)
        self.assertLess(up[1], min(q[1] for q in spots))
        self.assertGreater(low[1], max(q[1] for q in spots))

    def test_words_that_lie_on_nothing_stay_where_they_were(self):
        s = {"sketch": [chhaya_film.sk("karo1-0", "text", [[20, 30]], "ink", "", "kuan"), chhaya_film.sk("karo1-1", "text", [[60, 30]], "ink", "", "khet")], "unsketch": []}
        before = json.dumps(s)
        tk.shabd_saaf([{"sentences": [s]}])
        self.assertEqual(json.dumps(s), before)
        s = {"roman": "Yeh kuan hai, yaani paani ka ghar.", "sketch": [chhaya_film.sk("karo1-0", "text", [[20, 30]], "ink", "kuan", "kuan"), chhaya_film.sk("karo1-1", "text", [[20, 30]], "ink", "paani", "paani ka ghar")],
             "unsketch": [{"id": "karo1-0", "how": "fade", "on": "paani"}]}
        before = json.dumps(s)
        tk.shabd_saaf([{"sentences": [s]}])                              # the first goes on the word on which the second comes
        self.assertEqual(json.dumps(s), before)

    def test_what_strikes_a_word_out_goes_with_it(self):
        sk = chhaya_film.sk
        s = {"sketch": [sk("karo1-0", "text", [[50, 40]], "ink", "", "geela khet"), sk("karo1-1", "text", [[50, 41]], "ink", "", "sookha khet"), sk("karo1-1~k", "line", [[43, 39.7], [57, 39.7]], "red", "nahi")], "unsketch": []}
        tk.shabd_saaf([{"sentences": [s]}])
        at = {x["id"]: x["points"][0][1] for x in s["sketch"]}
        self.assertGreater(abs(at["karo1-1"] - at["karo1-0"]), 5.3)
        self.assertAlmostEqual(at["karo1-1~k"], at["karo1-1"] - 1.3, 1)

    def test_an_arrow_leaves_past_the_word_over_its_thing(self):
        khana = tk._shabd_khana({"text": "paani", "points": [[80, 69]]})
        way = tk._shabd_ke_paar([[80, 76], [79, 15]], khana)
        self.assertLess(way[0][1], khana[1] + 1)
        self.assertEqual(way[1], [79, 15])
        self.assertEqual(tk._shabd_ke_paar([[80, 76], [40, 74]], khana), [[80, 76], [40, 74]])       # it passes under the word
        self.assertEqual(tk._shabd_ke_paar([[15, 15], [79, 15]], khana), [[15, 15], [79, 15]])

    def test_a_corner_with_a_name_and_an_arrow_to_it_is_a_sign_and_nothing_meets_there(self):
        jagah = {"Khet": {"kona": {"at": [87, 15], "ghera": [9, 9]}}}
        badle = {"badle": ["Paani"], "ban": ["CO₂"], "par": "kona", "shabd": "paani"}
        sign = [{"likho": "fasal", "par": "kona", "shabd": "kam"}, {"teer": ["Kuan", "kona"], "shabd": "kam"}]
        _, s, _ = likha([{"karo": [badle, *sign]}], jagah)
        self.assertFalse(s[0]["reacts"])
        for rows in ([badle], [badle, sign[0]], [dict(badle, par="Khet ki mitti"), {"likho": "fasal", "par": "Khet ki mitti", "shabd": "kam"}, {"teer": ["Kuan", "Khet ki mitti"], "shabd": "kam"}]):
            _, s, _ = likha([{"karo": rows}], jagah)
            self.assertTrue(s[0]["reacts"], rows)

    def test_what_changes_changes_on_the_forms_word_when_the_line_does_not_name_what_comes_out(self):
        text = "Is mitti ke andar din bhar bahut si cheezein badalti rehti hain."
        _, s, _ = likha([{"karo": [{"badle": ["Paani"], "ban": ["CO₂"], "par": "Khet ki mitti", "shabd": "badalti"}]}], texts=[text])
        got = studio_film.timed(s[0]["reacts"], text, 6.0)[0]
        self.assertNotIn("kab", got)
        self.assertGreater(got["delay"], 2.0)
        named = studio_film.timed([dict(s[0]["reacts"][0])], "Mitti mein paani se CO₂ banti hai, aur baaki cheezein badalti hain.", 6.0)[0]
        self.assertLess(named["delay"], 2.0)                             # what comes out is named: on its name, as ever


class FromLineToLine(unittest.TestCase):
    """What was lost or doubled as one line gave way to the next: all 41 lines of 11.10.4 b's rehearsal laid side by side (2 January 2027). A field and a well of our own."""
    def test_a_large_word_that_is_said_again_stays_where_it_stands(self):
        bada = lambda shabd: {"bada": "GEELI MITTI", "par": "Khet ki mitti", "shabd": shabd}
        _, s, _ = likha([{"karo": [bada("Mitti")]}, {"karo": [bada("paani")]}, {"karo": [{"bada": "KUAN", "shabd": "kam"}]}])
        self.assertEqual([[(w["text"], w["do"]) for w in x["words"]] for x in s], [[("GEELI MITTI", "show")], [], [("GEELI MITTI", "gone"), ("KUAN", "show")]])

    def test_what_a_line_only_gives_a_name_to_goes_on_under_the_name(self):
        d = {"id": "a|b", "what": "dot", "spots": [[50, 50]], "pehle": 2, "kitne": 5, "chaal": [0.6, 2.4], "on": "chalti", "jaaye": [1, 1]}
        h = {"id": "x", "kya": "kaam", "pehle": 1.0, "kitne": 0.3, "on": "dheema"}
        naam = {"words": [{"text": "SINCHAI", "do": "show"}]}
        def go(was, s):
            rows = [json.loads(json.dumps(was)), json.loads(json.dumps(s))]
            tk.chalta_rahe([{"sentences": rows}])
            return rows[1]
        got = go({"dher": [d], "hote": [h]}, naam)
        self.assertEqual((got["dher"], got["hote"]), ([{"id": "a|b", "what": "dot", "spots": [[50, 50]], "pehle": 5, "kitne": 5, "chaal": [2.4, 2.4], "on": ""}], [dict(h, pehle=0.3, on="")]))
        for s in ({"words": []}, {**naam, "moves": [{"what": "H2O"}]}, {**naam, "dher": [dict(d, id="c|d")]}):       # no name is given, or the line shows something of its own
            self.assertEqual(go({"dher": [d]}, s).get("dher"), s.get("dher"))
        self.assertNotIn("dher", go({"dher": [dict(d, kitne=0)]}, naam))

    def test_a_question_mark_that_the_lines_between_have_answered_is_a_name(self):
        dabba = lambda: [{"naam": "Doosra dabba", "maan": {"naam": "?"}}]
        bol = {"thing": "Doosra dabba", "maan": {"naam": "Sookha", "neeche": "kam paani"}, "on": "sookha"}
        def go(beech, last=bol):
            shots = [{"place": "Chitra", "vastu": dabba(), "sentences": [{"roman": "Doosra raasta kya hai?"}]}, {"place": "Khet", "sentences": [{"roman": beech}]},
                     {"place": "Chitra", "vastu": dabba(), "sentences": [{"roman": "Do raaste hain."}, {"roman": "Ek sookha.", "badlo": [last]}]}]
            tk.sawaal_khula(shots)
            return [s["vastu"][0]["maan"]["naam"] for s in (shots[0], shots[2])]
        self.assertEqual(go("Mitti ka phatna sookha kehlata hai."), ["?", "Sookha"])
        self.assertEqual(go("Mitti phat jaati hai."), ["?", "?"])                                                    # not said yet: it opens on its own word
        self.assertEqual(go("Sookha.", {"thing": "Doosra dabba", "maan": {"roshan": 1}, "on": "ek"}), ["?", "?"])      # the chart never names it

    def test_the_camera_goes_into_the_place_of_that_name_and_out_of_it_again(self):
        worlds = {"Khet": JAGAH["Khet"], "Mitti ke andar": {"picture": "andar", "type": "cutaway", "at": {"Jad": [40, 40], "Mitti": [50, 8]}},
                  "Mitti ki sateh": {"picture": "sateh", "type": "cutaway", "at": {"mitti ke andar": [51, 72], "Mitti": [29, 48], "Ghaas": [50, 30]}}}
        rows = [{"n": i, "duniya": w, "kaam": ["samjhaana"], "shape": "kram", "kriya": "dikhna", "shabd": "", "raasta": "", "badlaav": "", "dekhna": "", "cheezein": []} for i, w in enumerate(("Mitti ki sateh", "Mitti ke andar", "Mitti ki sateh"), 1)]
        chhaya = {"duniya": [{"naam": w, "scale": "koshika"} for w in ("Mitti ki sateh", "Mitti ke andar")], "vastu_kosh": KOSH, "lines": rows}
        film, _ = chhaya_film.write(chhaya, {"worlds": worlds}, [{"roman": "Mitti dekho."}] * 3)
        a, b, c = film["shots"]
        self.assertEqual((b["dive"], b["enter"]), ({"x": 51.0, "y": 72.0}, ""))                                       # "Mitti" lies in both pictures, and was taken for the way out of the one
        self.assertEqual((c["dive"]["x"], c["enter"], c["enter_at"]), (-1, "zoom_out", {"x": 51, "y": 72}))

    def test_a_scene_opens_as_its_first_line_has_it(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("im.src=pehla(s)||s.img||''", page)
        own = next(x for x in page.splitlines() if x.startswith("function pehla("))
        if not shutil.which("node"):                                     # where no script runs, the page is at least asked that it does so
            return
        shots = [{"img": "a"}, {"img": "a", "sentences": [{}]}, {"img": "a", "sentences": [{"clip": {"frames": ["b", "c"]}}]}, {"img": "a", "sentences": [{"clip": {"frames": ["b", "c"], "order": [1, 0]}}]}, {"img": "a", "sentences": [{"clip": {"frames": ["b"], "overlay": True}}]}]
        done = subprocess.run(["node", "-e", f"{own};console.log(JSON.stringify({json.dumps(shots)}.map(s=>pehla(s)||s.img)))"], capture_output=True, text=True)
        self.assertEqual(json.loads(done.stdout), ["a", "a", "b", "c", "a"], done.stderr)

    def test_a_word_stands_clear_of_the_small_things_by_it(self):
        s = {"sketch": [chhaya_film.sk("karo1-0", "text", [[50, 38]], "ink", "", "kaam")], "unsketch": [], "dher": [{"what": "dot", "size": 1.3, "pehle": 2, "kitne": 2, "spots": [[49, 37], [51, 45]]}]}
        tk.shabd_saaf([{"sentences": [s]}])
        self.assertLess(s["sketch"][0]["points"][0][1], 33)


class WhatItLooksLike(unittest.TestCase):
    def test_energy_that_is_handed_on_is_a_spark_and_its_level_is_none(self):
        """11.5, 196 lines that BIE had not met: "energy ki chamak" goes from pigment to pigment on fourteen of them, and had no drawing."""
        from bie.brain import tasveer_karo
        what = lambda naam: tasveer_karo.kya(naam, {})[0]
        self.assertEqual([what(x) for x in ("Energy ki chamak", "Energy", "urja ki lehar", "Excitation")], ["spark"] * 4)
        self.assertEqual([what(x) for x in ("Energy ka star", "Energy level", "Aatishi sheesha")], ["", "", "lens"])


if __name__ == "__main__":
    unittest.main()
