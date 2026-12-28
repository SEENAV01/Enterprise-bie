"""A writer's short slip becomes a whole game in which the world answers (bie/brain/khel_parchi.py, tools/vm_claude_parchi.py). The
slips here are Claude's own small ones, of four subjects; no game of a book is made in a test."""
import argparse
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
for one in (str(ROOT), str(ROOT / "tools")):
    if one not in sys.path:
        sys.path.insert(0, one)

from bie.brain import khel_duniya as kd, khel_parchi as kp  # noqa: E402
import vm_claude_parchi as stage  # noqa: E402

SLIPS = {n: json.loads((ROOT / "tests/fixtures/parchi" / f"{n}.json").read_text(encoding="utf-8")) for n in ("brake", "chai", "gas", "dukaan")}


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

    def test_no_subject_is_named_in_the_code(self):
        text = Path(kp.__file__).read_text(encoding="utf-8").split('from __future__')[1].lower()
        for word in ("pressure", "velocity", "photosynth", "2.4", "stopping"):
            self.assertNotIn(word, text)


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

    def test_the_example_the_writer_learns_from_stands(self):
        slip = json.loads((ROOT / "bie/brain/khel/parchi_namuna.json").read_text(encoding="utf-8"))
        self.assertEqual(quick(slip)[1], [])
        self.assertIn("naap.gaadi", stage.cards())


if __name__ == "__main__":
    unittest.main()
