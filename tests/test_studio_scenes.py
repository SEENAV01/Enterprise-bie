"""The scene planner and the book of ways of showing (bie/brain/dikhana.py, studio stage scenes)."""
from __future__ import annotations

import json
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import vm_studio  # noqa: E402
from bie.brain import dikhana, studio_film  # noqa: E402

LINES = ["Seedhe raaste mein electron paani se chal kar NADP+ tak jaata hai.",
         "Phir 1961 mein Peter Mitchell ne nayi baat kahi.",
         "Baandh ki deewaar ke peeche paani ooncha ruka hota hai."]
GOOD = {"brief": "Electron, Mitchell, baandh.", "look": "membrane deep teal, lumen gold",
        "shots": [{"id": "G1", "type": "cutaway", "same_as": "",
                   "picture": "The whole thylakoid membrane, lumen gold below, PS II to FNR and ATP synthase in a row."},
                  {"id": "G2", "type": "photo", "same_as": "",
                   "picture": "A 1961 laboratory, a scientist (generic figure) at a microscope looking at a leaf."},
                  {"id": "G3", "type": "photo", "same_as": "",
                   "picture": "A real dam from the side: high reservoir behind the wall, the low river, pipe and turbine."}],
        "lines": [{"n": 1, "shot": "G1", "way": "ghatna", "tools": "reacts, moves", "relation": "sequence", "cue": "jaata",
                   "seen": "Water breaks at PS II on the lumen side and the electron runs fast through every carrier to "
                           "FNR, where NADP+ lights."},
                  {"n": 2, "shot": "G2", "way": "kahani", "tools": "photo, card", "relation": "none", "cue": "Mitchell",
                   "seen": "The scientist looks up from the microscope; a bulb lights over him; a bubble from his mouth."},
                  {"n": 3, "shot": "G3", "way": "misaal", "tools": "pins, card", "relation": "more_less", "cue": "ooncha",
                   "seen": "The high water behind the wall lights and a card 'zyada potential energy' stands by it."}]}


class FakeClient:
    def __init__(self, answers):
        self.answers, self.calls = list(answers), []

    def chat(self, *, model, messages, schema=None):
        self.calls.append({"messages": messages, "schema": schema})
        return {"content": self.answers.pop(0), "usage": {"input_tokens": 7, "output_tokens": 3}}


class TheBook(unittest.TestCase):
    def test_every_way_says_when_how_tools_and_its_passed_example(self):
        ids = [w["id"] for w in dikhana.kitaab()["ways"]]
        self.assertEqual(len(ids), len(set(ids)))
        for way in dikhana.kitaab()["ways"]:
            for key in ("naam", "kab", "kaise", "auzaar", "namuna"):
                self.assertTrue(way.get(key), f"{way['id']}: {key}")

    def test_the_passed_demos_are_in_the_book(self):
        ways = dikhana.ways()
        self.assertIn("routeS", ways["mechanism"]["namuna"])
        self.assertIn("TOP VIEW", ways["mechanism"]["kaise"])
        self.assertIn("van Helmont", ways["kahani"]["namuna"])
        self.assertIn("agarbatti", ways["misaal"]["namuna"])
        self.assertIn("rugby", ways["misaal"]["namuna"])

    def test_every_tool_the_book_names_is_a_tool_bie_has(self):
        self.assertEqual(dikhana.unknown_tools(), [])
        self.assertIn("same_as", dikhana.known_tools())
        self.assertNotIn("hologram", dikhana.known_tools())

    def test_the_planner_sees_every_way_and_every_line(self):
        text = dikhana.messages(LINES, "11.6.3 a")[0]["content"]
        for wid in dikhana.ways():
            self.assertIn(f"[{wid}]", text)
        self.assertIn("3. Baandh ki deewaar", text)
        self.assertIn(dikhana.GOAL, text)
        self.assertIn("NEW shot", text)


class TheChecks(unittest.TestCase):
    def test_a_good_plan_passes(self):
        self.assertEqual(dikhana.problems(GOOD, 3), [])
        self.assertEqual(dikhana.problems(GOOD, 3, LINES), [])

    def test_a_missing_line_is_named(self):
        plan = dict(GOOD, lines=GOOD["lines"][:2])
        self.assertTrue(any("missing [3]" in p for p in dikhana.problems(plan, 3)))

    def test_a_story_on_a_membrane_is_sent_back(self):
        lines = [dict(GOOD["lines"][0]), dict(GOOD["lines"][1], shot="G1"), dict(GOOD["lines"][2])]
        found = dikhana.problems(dict(GOOD, lines=lines), 3)
        self.assertTrue(any("story of people" in p for p in found))

    def test_an_everyday_example_needs_its_own_photo(self):
        shots = [dict(s) for s in GOOD["shots"]]
        shots[2]["type"] = "cutaway"
        self.assertTrue(any("everyday example" in p for p in dikhana.problems(dict(GOOD, shots=shots), 3)))

    def test_a_vague_line_and_an_unknown_way_are_named(self):
        lines = [dict(GOOD["lines"][0], seen="Picture stays."), dict(GOOD["lines"][1], way="kuch"), GOOD["lines"][2]]
        found = dikhana.problems(dict(GOOD, lines=lines), 3)
        self.assertTrue(any("concretely" in p for p in found))
        self.assertTrue(any("not in the book" in p for p in found))

    def test_a_place_seen_again_is_a_new_shot(self):
        lines = [GOOD["lines"][0], GOOD["lines"][1], dict(GOOD["lines"][2], shot="G1", way="ghatna")]
        self.assertTrue(any("same_as" in p for p in dikhana.problems(dict(GOOD, lines=lines), 3)))


class JoinedToTheEarlierParts(unittest.TestCase):
    """The review of 1 December 2026: the studio's scene plan speaks the relations of visual_verbs.json, carries the cue
    word of the scene-plan language and checks dikhaya-bola (shown_said, 5 November) on the plan."""

    def test_every_way_names_relations_from_the_closed_list(self):
        known = set(dikhana.relations())
        self.assertIn("reject", known)
        for way in dikhana.kitaab()["ways"]:
            self.assertTrue(way.get("rishte"), way["id"])
            self.assertLessEqual(set(way["rishte"]), known, way["id"])
        self.assertEqual(dikhana.ways()["galatfahmi"]["rishte"][0], "reject")

    def test_the_planner_is_told_how_each_relation_is_shown(self):
        text = dikhana.messages(LINES, "11.6.3 a")[0]["content"]
        self.assertIn("THE RELATIONS", text)
        self.assertIn("- reject: " + dikhana.relations()["reject"]["show"], text)
        self.assertIn("cue (the one word", text)
        enum = dikhana.schema()["properties"]["lines"]["items"]["properties"]["relation"]["enum"]
        self.assertIn("compulsory", enum)
        self.assertIn("none", enum)

    def test_a_cue_that_is_not_in_the_line_is_named(self):
        lines = [dict(GOOD["lines"][0], cue="banata"), GOOD["lines"][1], GOOD["lines"][2]]
        found = dikhana.problems(dict(GOOD, lines=lines), 3, LINES)
        self.assertTrue(any("line 1: cue 'banata'" in p for p in found))

    def test_names_the_line_says_are_found(self):
        self.assertEqual(dikhana.named_things("PS II se H\u207a jaate hain, ATP aur CO2; NCERT ka figure"),
                         ["PS II", "H\u207a", "ATP", "CO2"])
        self.assertEqual(dikhana.named_things("ADP aur Pi milte hain; CF0 ghoomta hai"), ["ADP", "Pi", "CF0"])

    def test_dikhaya_bola_on_the_plan(self):
        lines = [dict(GOOD["lines"][0], seen="Water breaks at PS II and the electron runs fast through every carrier."),
                 GOOD["lines"][1], GOOD["lines"][2]]
        found = dikhana.problems(dict(GOOD, lines=lines), 3, LINES)
        self.assertTrue(any("line 1: it says NADP+" in p for p in found))
        # an unknown relation is named too
        lines = [dict(GOOD["lines"][0], relation="kuch"), GOOD["lines"][1], GOOD["lines"][2]]
        self.assertTrue(any("relation 'kuch'" in p for p in dikhana.problems(dict(GOOD, lines=lines), 3)))

    def test_one_miss_in_twenty_is_inside_the_agreed_target(self):
        texts = [f"Line {n} mein ATP banta hai." for n in range(1, 21)]
        rows = [{"n": n, "shot": "G1", "way": "ghatna", "relation": "none", "cue": "banta", "tools": "reacts",
                 "seen": "ATP appears at the CF1 head on the stroma side and lights." if n != 7
                 else "The head of the machine turns once and lights on the stroma side."} for n in range(1, 21)]
        plan = dict(GOOD, shots=GOOD["shots"][:1], lines=rows)
        self.assertEqual(dikhana.problems(plan, 20, texts), [])

    def test_the_director_gets_the_cue_and_the_relation(self):
        notes = dikhana.to_plan(GOOD, "h11-6-3a", LINES)["parts"]["h11-6-3a"]
        self.assertIn("ON THE WORD 'jaata'", notes["1"])
        self.assertIn("RELATION more_less: " + dikhana.relations()["more_less"]["show"], notes["3"])
        self.assertNotIn("RELATION", notes["2"])
        self.assertIn("rishta: sequence", dikhana.page(GOOD, LINES, "t"))


class ThePlanForTheDirector(unittest.TestCase):
    def test_each_line_gets_its_shot_way_and_screen(self):
        plan = dikhana.to_plan(GOOD, "h11-6-3a", LINES)
        notes = plan["parts"]["h11-6-3a"]
        self.assertTrue(notes["1"].startswith("NEW SHOT G1"))
        self.assertIn("WAY kahani", notes["2"])
        self.assertIn("ON SCREEN: The high water", notes["3"])
        self.assertIn("HOW:", plan["brief"])

    def test_the_plan_reaches_the_films_stage_as_a_golden_plan(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "plan.json"
            path.write_text(json.dumps(dikhana.to_plan(GOOD, "h11-6-3a", LINES)), encoding="utf-8")
            q = {"id": "h11-6-3a", "teacher_lines": [{"roman": t, "note": ""} for t in LINES]}
            got = vm_studio.with_golden_plan([q], str(path))[0]
            self.assertIn("GOLDEN PLAN: NEW SHOT G1", got["teacher_lines"][0]["note"])
            self.assertTrue(got["golden"]["brief"])

    def test_the_director_is_no_longer_told_to_make_flat_figures(self):
        self.assertNotIn("simple flat figures", studio_film.GOLDEN_PART)
        self.assertIn("real-looking photo of the people", studio_film.GOLDEN_PART)


class TheStage(unittest.TestCase):
    def test_scenes_stage_writes_the_plan_after_one_mending_round(self):
        bad = dict(GOOD, lines=GOOD["lines"][:2])
        client = FakeClient([json.dumps(bad), json.dumps(GOOD)])
        q = {"id": "h11-6-3a", "teacher_lines": [{"roman": t} for t in LINES], "heading": {"title": "11.6.3"}}
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(vm_studio, "film_list", return_value=({}, [q])):
            out, summary = Path(folder), {}
            args = types.SimpleNamespace(course="NEET", max_rounds=3)
            vm_studio.scenes(args, client, "m", [], out, summary)
            self.assertEqual(summary["status"], "ok")
            self.assertEqual(summary["scenes"][0]["rounds"], 2)
            plan = json.loads((out / "plan.json").read_text(encoding="utf-8"))
            self.assertEqual(len(plan["parts"]["h11-6-3a"]), 3)
            self.assertIn("Screen par:", (out / "scenes" / "h11-6-3a.md").read_text(encoding="utf-8"))
            self.assertIn("missing [3]", client.calls[1]["messages"][-1]["content"])

    def test_the_stage_is_known_to_the_runner_and_the_vm(self):
        import codex_vm
        self.assertIn("scenes", vm_studio.STAGES)
        self.assertIn("scenes", codex_vm.STUDIO_STAGES)


if __name__ == "__main__":
    unittest.main()
