"""A writer's short slip becomes a whole game in which the world answers (bie/brain/khel_parchi.py, tools/vm_claude_parchi.py). The
slips here are Claude's own small ones, of four subjects; no game of a book is made in a test."""
import argparse
import copy
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
for one in (str(ROOT), str(ROOT / "tools")):
    if one not in sys.path:
        sys.path.insert(0, one)

from bie.brain import khel_chunav as kc, khel_duniya as kd, khel_parchi as kp, vastu  # noqa: E402
import vm_claude_parchi as stage  # noqa: E402

SLIPS = {n: json.loads((ROOT / "tests/fixtures/parchi" / f"{n}.json").read_text(encoding="utf-8")) for n in ("brake", "chai", "gas", "dukaan")}
CHUNO = {"gend": json.loads((ROOT / "tests/fixtures/parchi/gend.json").read_text(encoding="utf-8")),
         "cell": json.loads((ROOT / "bie/brain/khel/chunav_namuna.json").read_text(encoding="utf-8"))}


def spoiled(name, **change):
    out = copy.deepcopy(SLIPS[name])
    for path, value in change.items():
        here, *keys = out, *path.split("__")
        for k in keys[:-1]:
            here = here[int(k)] if isinstance(here, list) else here[k]
        last = int(keys[-1]) if isinstance(here, list) else keys[-1]
        if value is None:
            del here[last]
        else:
            here[last] = value
    return out


def quick(slip, points=None):
    """Everything but the players' trial, which takes seconds a step."""
    with mock.patch.object(kp, "_parkho", return_value=([], {})):
        return kp.banao(slip, points)


class ASlipBecomesAGame(unittest.TestCase):
    def test_four_subjects_become_whole_games(self):
        for name, slip in SLIPS.items():
            form, wrong = kp.banao(slip) if name in ("gas", "dukaan") else quick(slip)      # the players' trial takes seconds a step
            self.assertEqual(wrong, [], name)
            self.assertEqual([k["id"] for k in form["kadam"]], [n for n in ("duniya", "graph") if n in slip])
            self.assertEqual(kd.problems(form), [])
            self.assertLess(len(json.dumps(slip, ensure_ascii=False, separators=(",", ":"))), 4000)          # brake's whole form was 9,600 letters

    def test_the_slip_says_no_place_and_code_gives_each_thing_one(self):
        for name, slip in SLIPS.items():
            self.assertFalse({"x", "y", "dx", "dy", "size", "khidki", "panel"} & {k for x in (slip["duniya"]["cheezein"]) for k in x}, name)
            form, wrong = quick(slip)
            self.assertEqual(wrong, [])
            for x in form["kadam"][0]["cheezein"]:
                self.assertTrue("par" in x or {"x", "y"} <= set(x), (name, x["naam"]))

    def test_the_child_is_told_only_what_this_step_rests_on(self):
        form, _ = quick(SLIPS["chai"])
        said = [" ".join(x["en"] for x in k["jaankari"]) for k in form["kadam"]]
        self.assertIn("Wanted", said[0])
        self.assertNotIn("Moment asked", said[0])                    # the graph's question, not the alarm's
        self.assertNotIn("Wanted", said[1])
        slip = copy.deepcopy(SLIPS["chai"])
        n = next(n for n, x in slip["maan"].items() if x["kya"]["en"].lower().startswith("wanted"))
        slip["maan"][n]["kya"] = {"en": "a at the start", "hi": "a shuru mein"}
        self.assertIn("a at the start:", " ".join(x["en"] for x in quick(slip)[0]["kadam"][0]["jaankari"]))     # the symbol a, never A

    def test_a_curve_with_no_place_at_nought_stays_on_its_graph(self):
        form, _ = quick(SLIPS["gas"])
        k = form["kadam"][1]
        m = kd.maan_of(form, k)
        graph = next(x["maan"] for x in k["cheezein"] if x["naam"] == "Graph")
        ups = [y for _, y, _ in kd.rekhaen(form, k, m)["aage"]]
        self.assertLessEqual(max(ups), graph["y_tak"] * 1.02)


class IsItTrue(unittest.TestCase):
    def test_a_law_that_balances_and_is_wrong_is_caught_by_the_number_from_outside(self):
        _, wrong = quick(spoiled("brake", chaal__1__dar={"x": "v", "v": "-a / 2"}))
        self.assertTrue(any("says 40, this world comes to 68.75" in x for x in wrong), wrong)       # and the run itself is balanced
        _, wrong = quick(spoiled("chai", chaal__0__dar={"T": "-gira / 2"}, gawaah__0__maan={"garam0": 94, "kamra": 20, "gira": 8, "alarm": 4}, gawaah__0__kitna=78.9))
        self.assertTrue(any("its law or its numbers are wrong" in x for x in wrong), wrong)

    def test_the_line_it_names_says_that_number(self):
        points = {"2.4-k4": ["a"] * 6 + ["Triangle ka area 40 metre hai."], "2.4-k23": ["b"] * 18 + ["Wahi gaadi 40 m/s par 160 m mein rukegi."]}
        self.assertEqual(quick(SLIPS["brake"], points)[1], [])
        points["2.4-k4"][6] = "Triangle ka area 45 metre hai."
        self.assertTrue(any("does not say 40" in x for x in quick(SLIPS["brake"], points)[1]))
        self.assertTrue(any("names no line" in x for x in quick(SLIPS["brake"], {"2.4-k4": points["2.4-k4"]})[1]))

    def test_what_the_child_is_told_he_knows_is_what_the_world_gives(self):
        _, wrong = quick(spoiled("brake", graph__jaana__0__y="v1 * 2"))
        self.assertTrue(any("jaana" in x and "this world gives 10" in x for x in wrong), wrong)

    def test_an_idea_that_leads_to_the_right_place_is_no_wrong_idea(self):
        _, wrong = kp.banao(spoiled("dukaan", soch=[dict(SLIPS["dukaan"]["soch"][0], badlo={"mehnga": 0})]))
        self.assertTrue(any("the wrong idea mehnga" in x for x in wrong), wrong)


class ASlipWithAFault(unittest.TestCase):
    def test_every_field_left_out_or_of_another_kind_is_told_and_none_is_a_crash(self):
        def paths(o, p=()):
            for k, v in (o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else ()):
                yield (*p, k)
                yield from paths(v, (*p, k))
        silent = 0
        for path in [p for p in paths(SLIPS["gas"]) if p[-1] not in ("en", "hi")]:
            for value in ("gone", [], "no such number"):
                bad = copy.deepcopy(SLIPS["gas"])
                here = bad
                for k in path[:-1]:
                    here = here[k]
                if value == "gone":
                    del here[path[-1]]
                else:
                    here[path[-1]] = value
                form, wrong = quick(bad)
                self.assertTrue(form or wrong, path)
                silent += bool(form)
        self.assertLess(silent, 60)

    def test_what_the_writer_must_say_is_said_back_in_words(self):
        for slip, words in ((spoiled("brake", duniya__jagah="chaand"), "jagah is one of"), (spoiled("brake", graph__maan=None), "say what board is"),
                            (spoiled("chai", graph__x__kis="barabar"), "never changes"), (spoiled("gas", duniya=None, graph=None), "at least one"),
                            (spoiled("gas", duniya__cheezein__0__maan={"sui": 3}), "has no number 'sui'")):
            self.assertTrue(any(words in x for x in quick(slip)[1]), (words, quick(slip)[1]))

    def test_a_count_of_things_on_a_bare_line_is_sent_to_the_chain(self):
        """BIE's writer asked how many photons an NADPH needs with a dot on a line that could stand at 37.6 (job bi2-c): every check passed it."""
        bare = spoiled("gas", duniya__haath__ikai="", duniya__cheezein=[{"naam": "Ginti", "card": "naap.rekha", "maan": {"se": 0, "tak": 40}}])
        self.assertTrue(any("with ginti" in x for x in quick(bare)[1]), quick(bare)[1])
        self.assertFalse(any("with ginti" in x for name in SLIPS for x in quick(SLIPS[name])[1]))

    def test_what_a_sum_hangs_on_is_followed_down(self):
        P = {"hisaab": {"chahiye": "2 * har * n", "har": "agar(ek, 1, 2)", "pahuncha": "f + hath"}}
        self.assertEqual(kp._tak(P, "chahiye + 1"), {"chahiye", "har", "n", "ek"})
        self.assertIn("hath", kp._tak(P, "pahuncha"))

    def test_no_subject_is_named_in_the_code(self):
        text = Path(kp.__file__).read_text(encoding="utf-8").split('from __future__')[1].lower()
        for word in ("pressure", "velocity", "photosynth", "2.4", "stopping"):
            self.assertNotIn(word, text)


class WhatTheFirstRealSlipsTaught(unittest.TestCase):
    """29 December 2026: BIE's writer wrote its first eight slips; seven became games by the checks, and a look at each found what the
    checks had not asked. The slips here are our own."""
    TANKI = json.loads((ROOT / "tests/fixtures/parchi/tanki.json").read_text(encoding="utf-8"))

    def test_a_finger_goes_up_and_down_a_line_that_stands(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("playwright is not installed here")
        form, wrong = kp.banao(self.TANKI)
        self.assertEqual(wrong, [])
        k = form["kadam"][0]
        self.assertEqual((k["haath"]["par"], k["haath"]["taraf"]), ("Tanki", "V"))
        mark, other = [next(x for x in k["cheezein"] if x["naam"] == n)["maan"] for n in ("Nishaan", "Ek minute")]
        self.assertGreater(mark["naam_hat"], other["naam_hat"] + 10)                       # "you" does not write over "after 1 min"
        with tempfile.TemporaryDirectory() as tmp:
            page_file = Path(tmp) / "khel.html"
            kp.page([form], page_file)
            with sync_playwright() as p:
                try:
                    browser = p.chromium.launch()
                except Exception as exc:
                    raise unittest.SkipTest(f"no browser here: {exc}")
                page = browser.new_page(viewport={"width": 1180, "height": 740})
                page.goto(page_file.as_uri())
                spot = "() => { const g = document.querySelector('.pakad circle:nth-child(3)').getBoundingClientRect(); return [g.x + g.width / 2, g.y + g.height / 2]; }"
                win = page.evaluate("() => KHEL.state().sthiti.hal.beech")
                x, y = page.evaluate(spot)
                there = page.evaluate("v => { const was = KHEL.state().hand; KHEL.rakho(v); const a = (" + spot + ")(); KHEL.rakho(was); return a; }", win)
                self.assertGreater(abs(there[1] - y), 40)                                   # it stands somewhere else, up or down
                self.assertLess(abs(there[0] - x), 1)
                page.mouse.move(x, y)
                page.mouse.down()
                page.mouse.move(x, (y + there[1]) / 2)
                page.mouse.move(*there)
                page.mouse.up()
                page.click("#chalao")
                page.wait_for_function("() => KHEL.state().phase === 'dekho'")
                self.assertEqual(page.evaluate("() => KHEL.log[0].kya"), "jeet")
                browser.close()

    def test_a_stage_that_begins_at_its_own_end_is_not_over(self):
        d = {"maan": {"v": {"shuru": 20}}, "halat": {"y": 0, "w": "v"}, "chaal": [{"id": "hawa", "dar": {"y": "w", "w": "-10"}, "tak": "-y"}], "had": "9"}
        self.assertAlmostEqual(kd.chalao(d, {"v": 20.0})["T"], 4, places=6)                 # thrown up from the ground: it is on the ground at the first instant too
        self.assertEqual(kd.chalao(d, {"v": 0.0})["T"], 0)                                  # at rest there, it is over

    def test_what_is_told_at_the_win_is_the_worlds_number_not_the_fingers(self):
        slip = copy.deepcopy(SLIPS["chai"])
        slip["graph"]["jeet"] = {"en": "Yes, {andaza|~1} °C.", "hi": "Haan, {andaza|~1} °C."}
        self.assertEqual(quick(slip)[0]["kadam"][1]["jeet"]["en"], "Yes, {T|~1} °C.")

    def test_the_only_car_is_not_called_car_and_nothing_flickers(self):
        slip = copy.deepcopy(SLIPS["brake"])
        car = next(x for x in slip["duniya"]["cheezein"] if x["card"] == "naap.gaadi")
        car["maan"]["naam"] = "Gaadi"
        slip["duniya"]["cheezein"].append({"naam": "Meter", "card": "naap.meter", "maan": {"maan": "v", "se": 0, "tak": 30, "kadam": 5, "ikai": "m/s"}})
        form, wrong = quick(slip)
        self.assertEqual(wrong, [])
        there = {x["naam"]: x for x in form["kadam"][0]["cheezein"]}
        self.assertNotIn("naam", there[car["naam"]]["maan"])
        self.assertEqual(kd._num(there["Meter"]["maan"]["maan"], {"v": 13.4712}), 13.5)
        road = next(x for x in form["kadam"][0]["cheezein"] if x["card"] == "naap.rekha")
        self.assertLess(there["Meter"]["y"] * 0.5625, road["y"] * 0.5625 - 12)              # it hangs over the road; no car drives through it

    def test_the_way_of_a_thing_is_its_own_run(self):
        slip = copy.deepcopy(self.TANKI)
        slip["duniya"]["cheezein"].append({"naam": "Chhaap", "card": "naap.raasta", "par": "Tanki", "maan": {"chhaap": 1}})
        form, wrong = quick(slip)
        self.assertEqual(wrong, [])
        self.assertEqual(next(x for x in form["kadam"][0]["cheezein"] if x["naam"] == "Chhaap")["taar"], {"ty": "h"})


class WhatTheNextSlipsTaught(unittest.TestCase):
    """The same day, sixteen more slips by the writer: what was sent back to him, or looked wrong, and is code's work now."""
    TANKI = WhatTheFirstRealSlipsTaught.TANKI

    def made(self, change=None):
        slip = copy.deepcopy(self.TANKI)
        (change or (lambda p: None))(slip)
        form, wrong = quick(slip)
        self.assertEqual(wrong, [])
        return form, form["kadam"][0]

    def test_a_depth_stands_on_its_line_the_other_way(self):
        def depth(p):                                                                       # the same water, told as the way down from the brim: the line goes from -120 to 0
            line, level, minute, mark = p["duniya"]["cheezein"]
            line["maan"].update(se=-120, tak=0, naam="depth (cm)")
            level["maan"]["maan"], minute["maan"]["maan"], mark["maan"]["maan"] = "-h", "-(bhari + nal - chhed)", "nishaan"
        form, k = self.made(depth)
        mark = next(x for x in k["cheezein"] if x["naam"] == "Nishaan")
        self.assertEqual((k["haath"]["ulta"], mark["maan"]["maan"]), (True, "-(nishaan)"))
        _, wrong = quick(dict(copy.deepcopy(self.TANKI), duniya=dict(self.TANKI["duniya"], cheezein=[dict(self.TANKI["duniya"]["cheezein"][0], maan={"khadi": 1, "se": 0, "tak": 50, "naam": "level (cm)"}), *self.TANKI["duniya"]["cheezein"][1:]])))
        self.assertIn("goes from 0 to 120 and its line Tanki only from 0 to 50", " ".join(wrong))

    def test_what_he_sets_is_never_marked_on_a_scale_of_something_else(self):
        def tap(p):                                                                         # he sets how fast the tap runs; the only line is the level's
            p["maan"].pop("nal")
            p["maan"]["had_tak"] = {"kya": {"en": "fill up to", "hi": "yahan tak bharo"}, "ikai": "cm", "shuru": 80, "badle": [60, 110, 5]}
            p["theek"] = ["(had_tak - bhari) / kitni_der + chhed < 19", "(had_tak - bhari) / kitni_der > 2"]
            p["gawaah"][0]["maan"]["nal"] = 9
            p["duniya"].update(haath={"naam": "nal", "kya": {"en": "tap", "hi": "nal"}, "ikai": "cm/min", "se": 0, "tak": 20}, lakshya="h - had_tak", cheezein=[
                {"naam": "Paani", "card": "naap.rekha", "maan": {"se": 0, "tak": 200, "naam": "level (cm)"}},
                {"naam": "Level", "card": "naap.bindu", "par": "Paani", "maan": {"maan": "h"}}, {"naam": "Yahan tak", "card": "naap.nishan", "par": "Paani", "maan": {"maan": "had_tak", "naam": "up to"}},
                {"naam": "Nal", "card": "naap.nishan", "par": "Paani", "maan": {"maan": "nal", "naam": "tap"}}])
        form, k = self.made(tap)
        self.assertEqual((k["haath"]["taraf"], "par" in k["haath"], [x["naam"] for x in k["cheezein"]]), ("S", False, ["Paani", "Level", "Yahan tak"]))      # no "9 cm/min" at 9 cm
        self.assertEqual(kd.problems(form), [])
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("playwright is not installed here")
        with tempfile.TemporaryDirectory() as tmp:
            page_file = Path(tmp) / "khel.html"
            kp.page([form], page_file)
            with sync_playwright() as p:
                try:
                    browser = p.chromium.launch()
                except Exception as exc:
                    raise unittest.SkipTest(f"no browser here: {exc}")
                page = browser.new_page(viewport={"width": 844, "height": 390})
                page.goto(page_file.as_uri())
                page.locator(".patti input").fill(str(round(page.evaluate("() => KHEL.state().sthiti.hal.beech") * 10) / 10))
                page.click("#chalao")
                page.wait_for_function("() => KHEL.state().phase === 'dekho'")
                self.assertEqual(page.evaluate("() => KHEL.log[0].kya"), "jeet")
                self.assertIn("cm/min", page.inner_text(".patti output"))
                browser.close()

    def test_words_on_words_are_cleared_by_code_and_not_sent_back(self):
        def crowd(p):
            p["duniya"]["cheezein"][2]["maan"] = {"maan": "h", "naam": "how high water is now"}      # stands where his own mark stands at the win
        form, k = self.made(crowd)
        said = {x["naam"]: x["maan"] for x in k["cheezein"]}
        self.assertNotEqual(said["Nishaan"].get("naam_hat"), said["Ek minute"].get("naam_hat"))      # one of the two words has moved off the other
        self.assertGreater(len(kd.sthitiyan(form, k, 8)["list"]), 5)

    def test_a_car_is_on_its_road_when_the_run_begins(self):
        slip = copy.deepcopy(CHUNO["gend"])
        slip["chunav"]["cheezein"] = [{"naam": "Sadak", "card": "naap.rekha", "maan": {"se": 0, "tak": 120, "naam": "metre"}}, {"naam": "Gaadi", "card": "naap.gaadi", "par": "Sadak", "maan": {"maan": "w * t"}}, *slip["chunav"]["cheezein"][:2]]
        form, wrong = quick(slip)
        self.assertEqual(wrong, [])
        k = form["kadam"][0]
        road, maan = next(x for x in k["cheezein"] if x["naam"] == "Sadak"), kd.maan_of(form, k)
        run = kd.chalao(form, maan)
        start = lambda: kd.gayab(kd.manch(form, k, maan, dict(kd.pal(form, run, 0.0), s=0.0, chala=0.0, pakka=0.0), run)["duniya"])
        self.assertEqual(start(), [])
        road["maan"]["se"] = 0                                                               # as the slip said it: its front at 0, its body before the road
        self.assertEqual(start(), ["Gaadi"])

    def test_two_that_fall_side_by_side_and_the_straight_way_of_one(self):
        things = [{"naam": "Line", "card": "naap.rekha", "maan": {"khadi": 1}}, *[{"naam": n, "card": "naap.bindu", "par": "Line", "maan": {"maan": v, "naam": n}} for n, v in (("stone", "y"), ("paper", "z"))]]
        d = {"maan": {"x0": {"shuru": 4}}, "halat": {"y": 0, "z": 0}, "chaal": [{"id": "gir", "dar": {"y": "-9", "z": "-3"}}], "had": "2"}
        kp._saaf(things, [{"x0": 4.0}], d, {"y", "z", "t"})
        self.assertGreater(things[2]["dx"] - things[1]["dx"], 10)
        self.assertNotEqual(things[1]["maan"]["rang"], things[2]["maan"]["rang"])
        field = [{"naam": "F", "card": "naap.maidan", "maan": {}}, {"naam": "Ball", "card": "naap.gola", "par": "F", "maan": {"x": "x0", "y": "y"}}, {"naam": "Way", "card": "naap.raasta", "par": "F", "maan": {"chhaap": 1, "naam": "path"}}]
        kp._saaf(field, [{"x0": 4.0}], d, {"y", "z", "t"})
        self.assertEqual((field[2]["taar"], "naam" in field[2]["maan"]), ({"tx": "x0", "ty": "y"}, False))
        run = kd.chalao(d, {"x0": 4.0})
        self.assertEqual([k[1] for k in kd._taar_of("x0", run, {})], [4.0, 4.0])             # it goes straight down at 4, and does not drift with the clock
        with self.assertRaises(kd.DuniyaError):
            kd._taar_of("kuchh", run, {})

    def test_arrows_along_the_way_have_one_room(self):
        def arrows(p):
            p["chunav"]["cheezein"] = [{"naam": n, "card": "naap.teer", "maan": {"maan": v, "naam": n}} for n, v in (("v", "upar * w"), ("a", "upar * a * agar(chala, 1, 0)"))] + p["chunav"]["cheezein"][:2]
        slip = copy.deepcopy(CHUNO["gend"])
        arrows(slip)
        form, wrong = kp.banao(slip)
        self.assertEqual(wrong, [])
        k = form["kadam"][0]
        v, a = [next(x for x in k["cheezein"] if x["naam"] == n) for n in ("v", "a")]
        self.assertGreater(a["y"] - v["y"], 5)
        self.assertEqual(v["maan"]["size"], a["maan"]["size"])
        self.assertNotIn("chala", a["maan"]["maan"])
        self.assertTrue(all({"v", "a"} <= set(q["chhupa"]) for q in kc.sthitiyan(form, k, 4)["list"]))      # no "a = 0" before he has said what a is

    def test_a_number_that_is_a_word_is_said_by_its_word(self):
        slip = copy.deepcopy(CHUNO["gend"])
        slip["chunav"]["kahe"] = {"en": "Plus is {upar}. Give each its sign.", "hi": "Plus {upar} hai. Dono ko sign do."}
        form, wrong = kp.banao(slip)
        self.assertEqual(wrong, [])
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("playwright is not installed here")
        with tempfile.TemporaryDirectory() as tmp:
            kp.page([form], Path(tmp) / "khel.html")
            with sync_playwright() as p:
                try:
                    browser = p.chromium.launch()
                except Exception as exc:
                    raise unittest.SkipTest(f"no browser here: {exc}")
                page = browser.new_page()
                page.goto((Path(tmp) / "khel.html").as_uri())
                said = page.inner_text("#lakshya")
                browser.close()
        self.assertIn("Plus is up.", said)
        self.assertIn("Plus upar hai.", said)


def renamed(slip):
    """The same slip with every number of its world called by another name, wherever it is named."""
    names = {*slip["maan"], *slip["halat"], *(slip.get("hisaab") or {})}

    def said(v):
        if "{" in v:                               # a sentence: the numbers told in it
            return re.sub(r"\{([^{}|]+)", lambda m: "{" + said(m[1]), v)
        try:
            inside = kd.naam_of(v)
        except (kd.DuniyaError, vastu.VastuError):
            return v
        return re.sub(r"[A-Za-z_]\w*", lambda m: m[0] + "Q" if m[0] in names else m[0], v) if inside & names else v

    def go(x, key=""):
        if isinstance(x, dict):
            own = key in ("maan", "halat", "hisaab", "dar", "phir", "badlo")
            return {k + "Q" if own and k in names else k: go(v, k) for k, v in x.items()}
        if isinstance(x, list):
            return [go(v, key) for v in x]
        return said(x) if isinstance(x, str) and ("{" in x or key not in ("card", "id", "en", "rang", "point", "jagah", "ikai")) else x
    out = go(slip)
    for part in ("duniya", "graph", "chunav"):     # a card's own numbers keep their names; only what stands in them is renamed
        for x, y in zip((slip.get(part) or {}).get("cheezein") or [], (out.get(part) or {}).get("cheezein") or []):
            y["maan"] = dict(zip(x["maan"], y["maan"].values()))
    return out


class TheWorldStandsInTheSlip(unittest.TestCase):
    def test_every_name_changed_everywhere_alike_changes_nothing(self):
        """Another AI's three worlds stopped at 44 of 55 such names (29 December 2026): its engine had the world written in itself."""
        def numbers(form, k):
            return [[round(v, 9) for v in q["maan"].values()] for q in (kc if "chunav" in k else kd).sthitiyan(form, k, 4)["list"]]
        for name, slip in {**SLIPS, **CHUNO}.items():
            other = renamed(slip)
            self.assertFalse(set(slip["maan"]) & set(other["maan"]), name)
            (a, wrong), (b, wrong_b) = quick(slip), quick(other)
            self.assertEqual((wrong, wrong_b), ([], []), name)
            for x, y in zip(a["kadam"], b["kadam"]):
                self.assertEqual([t["naam"] for t in x["cheezein"]], [t["naam"] for t in y["cheezein"]], name)
                self.assertEqual(numbers(a, x), numbers(b, y), name)


class HeSaysHowItIs(unittest.TestCase):
    """``chunav``: he chooses, his world runs, the true one beside it."""

    def made(self, slip):
        form, wrong = kp.banao(slip)
        self.assertEqual(wrong, [])
        return form, form["kadam"][0]

    def test_the_truth_is_the_worlds_and_changes_with_the_situation(self):
        for name, slip in CHUNO.items():
            form, k = self.made(slip)
            self.assertEqual(kd.problems(form), [])
            pool = kc.sthitiyan(form, k, 12)["list"]
            self.assertGreater(len({tuple(q["sahi"]) for q in pool}), 2, name)
            for q in pool:
                self.assertEqual(kc.chuna(form, k, q["maan"], q["sahi"]), q["maan"])
                for i, order in enumerate(q["kram"]):
                    self.assertEqual(sorted(order), list(range(len(k["chunav"][i]["vikalp"]))))
        form, k = self.made(CHUNO["gend"])             # plus is down: the ball thrown up starts with minus and is pulled by plus
        self.assertEqual(kc.sahi(form, k, kd.maan_of(form, k, {"upar": -1, "phenka": 1})), [1, 0])
        self.assertEqual(kc.sahi(form, k, kd.maan_of(form, k, {"upar": 1, "phenka": 1})), [0, 1])

    def test_what_would_tell_him_waits_till_he_has_chosen(self):
        form, k = self.made(CHUNO["gend"])
        self.assertTrue(all(q["chhupa"] == ["Velocity", "Acceleration"] for q in kc.sthitiyan(form, k, 6)["list"]))
        slip = copy.deepcopy(CHUNO["gend"])
        slip["chunav"]["kahe"] = {"en": "Here a is {a}. Give the signs.", "hi": "Yahan a {a} hai. Sign do."}
        self.assertTrue(any("kahe says a, which he is to choose" in x for x in kp.banao(slip)[1]), kp.banao(slip)[1])
        self.assertFalse([x for x in k["jaankari"] if "{a}" in x["en"] or "{v0}" in x["en"]])

    def test_what_teaches_nothing_is_sent_back(self):
        def said(change, name="gend"):
            slip = copy.deepcopy(CHUNO[name])
            change(slip)
            return " ".join(kp.banao(slip)[1])

        def still(p):                                  # which way is plus never changes: one answer is right every time
            for n in ("upar", "phenka"):
                p["maan"][n].pop("badle")
        self.assertIn("remembered and not thought", said(still))
        self.assertIn("goes on the screen as the true one does", said(lambda p: p["chunav"].update(cheezein=[x for x in p["chunav"]["cheezein"] if x["naam"] in ("Unchai",)] + [
            {"naam": "Nishaan", "card": "naap.nishan", "par": "Unchai", "maan": {"maan": 0, "naam": "start"}}])))
        self.assertIn("no option says so", said(lambda p: p["chunav"]["chunna"][1]["vikalp"].pop(0)))
        self.assertIn("a blind choice wins 50%", said(lambda p: p["chunav"]["chunna"][0]["vikalp"].pop(2), "cell"))
        self.assertIn("no wrong idea is a choice", said(lambda p: p.update(soch=[{"id": "x", "badlo": {"v": 3}, "kahe": p["soch"][0]["kahe"]}])))

    def test_what_is_only_the_shown_number_in_other_words_is_no_question(self):
        # job bi7-a (30 December 2026): "Regeneration is shut" on the card, and "is it made again?" to be answered
        slip = copy.deepcopy(CHUNO["cell"])
        slip["maan"]["nal"] = {"kya": {"en": "tap", "hi": "nal"}, "ikai": "", "shuru": -1, "badle": [-1, 1, 1], "shabd": {"1": {"en": "in", "hi": "andar"}, "-1": {"en": "out", "hi": "bahar"}, "0": {"en": "shut", "hi": "band"}}}
        slip["chunav"].update(maan={"disha": "nal"}, kahe={"en": "The tap runs {nal}.", "hi": "Nal {nal} chalta hai."})
        slip["theek"] = ["1"]
        slip["soch"] = [{"id": "ulta", "badlo": {"disha": "0 - nal"}, "jab": "abs(nal)", "kahe": {"en": "You took it the other way round.", "hi": "Tumne ulta maana."}}]
        self.assertIn("is the number he is shown as nal: he copies it", " ".join(kp.banao(slip)[1]))
        self.assertNotIn("he copies it", " ".join(kp.banao(CHUNO["cell"])[1]))

    def test_a_unit_that_was_not_said_is_not_made_up(self):
        slip = copy.deepcopy(CHUNO["cell"])
        slip["chunav"]["cheezein"][2]["maan"].pop("ikai")                         # the card's own unit is the joule
        form = kp.banao(slip)[0]
        self.assertEqual(next(x for k in form["kadam"] for x in k["cheezein"] if x["naam"] == "Paani")["maan"]["ikai"], "")

    def test_two_ideas_that_choose_alike_are_held_against_no_one(self):
        form, k = self.made(CHUNO["gend"])
        maan = kd.maan_of(form, k, {"upar": -1, "phenka": 1})
        ideas = kc.soch_ke(form, k, maan, kc.sahi(form, k, maan))
        self.assertEqual(set(ideas), {"g-ulta", "neeche-minus"})
        self.assertEqual(kc.akele(ideas), {})

    def test_every_field_left_out_or_of_another_kind_is_told_and_none_is_a_crash(self):
        def paths(o, p=()):
            for k, v in (o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else ()):
                yield (*p, k)
                yield from paths(v, (*p, k))
        for path in [p for p in paths(CHUNO["cell"]) if p[-1] not in ("en", "hi")]:
            for value in ("gone", [], "no such number", 7):
                bad = copy.deepcopy(CHUNO["cell"])
                here = bad
                for k in path[:-1]:
                    here = here[k]
                if value == "gone":
                    del here[path[-1]]
                else:
                    here[path[-1]] = value
                form, wrong = quick(bad)
                self.assertTrue(form or wrong, path)

    def test_he_plays_it_in_the_browser(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("playwright is not installed here")
        form, k = self.made(CHUNO["gend"])
        with tempfile.TemporaryDirectory() as tmp:
            page_file = Path(tmp) / "khel.html"
            kp.page([form], page_file)
            with sync_playwright() as p:
                try:
                    browser = p.chromium.launch()
                except Exception as exc:
                    raise unittest.SkipTest(f"no browser here: {exc}")
                page = browser.new_page(viewport={"width": 844, "height": 390})
                faults = []
                page.on("pageerror", lambda e: faults.append(str(e)))
                page.goto(page_file.as_uri())
                seen = "n => [...document.querySelectorAll('.duniya svg > g:nth-of-type(2) > g')].map(g => g.childNodes.length > 0)"

                def say(pick):
                    for i, j in enumerate(pick):
                        page.click(f'#chunav button[data-i="{i}"][data-j="{j}"]')
                    page.click("#chalao")
                    page.wait_for_function("() => KHEL.state().phase === 'dekho'")
                    return page.evaluate("() => KHEL.log[KHEL.log.length - 1]")
                now = page.evaluate("() => KHEL.state().sthiti")
                self.assertTrue(page.is_disabled("#chalao"))
                for pick in ([0, 0], [0, 1], [1, 0], [1, 1]):                                   # the page's world is Python's, whichever he says
                    said = page.evaluate("p => Duniya.chalao(PACK.duniya[0].form, Duniya.chuna(PACK.duniya[0].form, PACK.duniya[0].form.kadam[0], KHEL.state().sthiti.maan, p)).ant", pick)
                    for n, v in kd.chalao(form, kc.chuna(form, k, now["maan"], pick))["ant"].items():
                        self.assertAlmostEqual(v, said[n], places=7)
                self.assertEqual(page.evaluate(seen), [True, False, False, True])            # the arrows wait; the line and the ball stand there
                got = say(now["soch"]["g-ulta"])
                self.assertEqual((got["kya"], got["soch"]), ("soch", "g-ulta"))
                self.assertGreater(page.evaluate("() => document.querySelectorAll('.saaya > g > *').length"), 0)     # the true world beside his
                self.assertEqual(say(now["sahi"])["kya"], "jeet")
                page.click("#nayi")
                self.assertTrue(page.is_disabled("#chalao"))
                self.assertNotEqual(page.evaluate("() => KHEL.state().sthiti.sahi"), now["sahi"])
                for size in ({"width": 390, "height": 780}, {"width": 1180, "height": 740}):
                    page.set_viewport_size(size)
                    self.assertTrue(page.evaluate("() => [...document.querySelectorAll('#chunav button, #chalao')].every(b => { const r = b.getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth && r.bottom <= innerHeight && r.height >= 44; })"))
                self.assertEqual(faults, [])
                browser.close()


class TheStage(unittest.TestCase):
    form = {"baatein": [{"point": "4.2-k3", "khel": {"chaal": "khud badlo", "lakshya": "Sabse achha price rakho"}, "galat": []},
                        {"point": "4.2-k4", "khel": {"chaal": "chhaanto", "lakshya": "Cards baanto"}}, {"point": "4.2-k5", "khel": {"nahi": "sirf kahani"}}]}

    def test_slips_are_asked_for_made_mended_and_counted(self):
        asked = []
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)

            def ask(words, sitting):
                asked.append(words)
                slip = SLIPS["dukaan"] if len(asked) > 1 else spoiled("dukaan", gawaah__0__kitna=900)
                (work / "khel-h4-2.json").write_text(json.dumps({"khel": [slip, {"point": "4.2-k4", "nahi": "chhaantna", "kyun": "do tokri"}]}), encoding="utf-8")
                return "s1", {"input_tokens": 1, "output_tokens": 1}
            got = stage.likho(ask, work, title="4.2 Demand", thought={"h4-2": self.form}, points={"h4-2": ["4.2-k3", "4.2-k4", "4.2-k5"]},
                              texts={"h4-2": ["Price badhega toh kam log lenge.", "b", "c"]}, script_points={}, model=None)
            page = (work / "khel-duniya.html").read_text(encoding="utf-8")
            kept = json.loads((work / "khel-parchi.json").read_text(encoding="utf-8"))
        self.assertEqual((got["points"], got["bane"], got["nahi"], got["problems"]), (2, 1, {"chhaantna": 1}, []))
        self.assertIn("[4.2-k3] (h4-2)\n  line 1: Price badhega", asked[0])
        self.assertNotIn("4.2-k5", asked[0])                          # a story asks for no game
        self.assertIn("says 900, this world comes to 600", asked[1])
        self.assertIn("4.2-k3", kept["bane"])
        self.assertIn("The best price", page)

    def test_slips_of_an_earlier_run_that_stand_are_asked_of_nobody(self):
        """31 December 2026: one picture of a heading was to be ordered again, and all its slips would have been written and paid for with it."""
        points, texts = {"h4-2": ["4.2-k3", "4.2-k4", "4.2-k5"]}, {"h4-2": ["Price badhega toh kam log lenge.", "b", "c"]}
        before = {"khel": [SLIPS["dukaan"], {"point": "4.2-k4", "nahi": "chhaantna", "kyun": "do tokri"}], "bane": ["4.2-k3"]}

        def go(kept):
            asked = []
            with tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp)

                def ask(words, sitting):
                    asked.append(words)
                    (work / "khel-h4-2.json").write_text(json.dumps({"khel": [{"point": "4.2-k4", "nahi": "jodna", "kyun": "tukde"}]}), encoding="utf-8")
                    return "s1", {"input_tokens": 1, "output_tokens": 1}
                got = stage.likho(ask, work, title="4.2 Demand", thought={"h4-2": self.form}, points=points, texts=texts, script_points={}, model=None, kept=kept)
                return got, asked, json.loads((work / "khel-parchi.json").read_text(encoding="utf-8")), (work / "khel-duniya.html").exists()
        stands = stage.rakhe(before, {"h4-2": self.form}, texts, {"h4-2": self.form}, texts)
        self.assertEqual(sorted(stands), ["4.2-k3", "4.2-k4"])
        got, asked, slips, page = go(stands)
        self.assertEqual((asked, got["steps"], got["rakhe"], got["bane"], got["nahi"], page), ([], [], 2, 1, {"chhaantna": 1}, True))
        self.assertEqual([x["point"] for x in slips["khel"]], ["4.2-k3", "4.2-k4"])
        changed = json.loads(json.dumps(self.form))              # the row of one point was written anew: that one alone is asked for again, and stands in its place
        changed["baatein"][1]["khel"]["lakshya"] = "Naya lakshya"
        got, asked, slips, _ = go(stage.rakhe(before, {"h4-2": self.form}, texts, {"h4-2": changed}, texts))
        self.assertEqual((len(asked), got["rakhe"], got["bane"], got["nahi"]), (1, 1, 1, {"jodna": 1}))
        self.assertIn("[4.2-k4]", asked[0])
        self.assertNotIn("[4.2-k3]", asked[0])
        self.assertEqual([x["point"] for x in slips["khel"]], ["4.2-k3", "4.2-k4"])
        self.assertEqual(stage.rakhe(before, {"h4-2": self.form}, texts, {"h4-2": self.form}, {"h4-2": ["Another line.", "b", "c"]}), {})      # another script
        self.assertEqual(sorted(stage.rakhe(dict(before, bane=[]), {"h4-2": self.form}, texts, {"h4-2": self.form}, texts)), ["4.2-k4"])      # what never became a game is tried again

    def test_the_example_the_writer_learns_from_stands(self):
        slip = json.loads((ROOT / "bie/brain/khel/parchi_namuna.json").read_text(encoding="utf-8"))
        self.assertEqual(quick(slip)[1], [])
        self.assertEqual(kp.banao(CHUNO["cell"])[1], [])
        self.assertIn("naap.gaadi", stage.cards())
        words = stage.task({"h4-2": [("4.2-k3", ["Price badhega."], {})]}, "4.2 Demand", Path("w"), None)
        self.assertIn('"chunav"', words)
        self.assertIn(CHUNO["cell"]["chunav"]["kahe"]["en"], words)


if __name__ == "__main__":
    unittest.main()
