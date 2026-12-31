"""A film picture's places by one look (tools/ek_nazar.py): the question, what is read of the answer, and what stays the maker's. The client is a stand-in; no picture is looked at."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import ek_nazar as fj  # noqa: E402

NEED = {"names": ["Chakki", "Nadi", "Khet"], "people": False, "parts": ["Chakki"], "levels": False, "air": False, "flow": "paani nadi mein neeche bahe", "dive_from": "", "turn_after": ""}
P = lambda *q: [{"x": x, "y": y} for x, y in q]
GOOD = {"kind": "photo", "wrong": "", "places": [{"name": "Chakki", "seen": True, "points": P((50, 40))}, {"name": "Nadi", "seen": True, "points": P((10, 80), (40, 82), (90, 85))}, {"name": "Khet", "seen": True, "points": P((20, 55))}],
        "parts": [{"name": "Chakki", "seen": True, "view": "front", "looks": "a round grey stone", "box": [40, 30, 60, 50], "inside": P((50, 40), (45, 40), (55, 41), (50, 34), (80, 40)), "outside": P((38, 40), (62, 40))}],
        "people": [], "levels": [], "flow": P((10, 80), (90, 85)), "clear": P((50, 10), (80, 20), (50, 42))}


class WhatIsReadOfTheAnswer(unittest.TestCase):
    def test_a_good_look_is_the_worlds_map(self):
        got, bad = fj.padho(GOOD, NEED, "gaon")
        self.assertEqual(bad, [])
        self.assertEqual((got["picture"], got["type"], got["at"]), ("gaon", "photo", {"Chakki": [50.0, 40.0], "Nadi": [[10.0, 80.0], [40.0, 82.0], [90.0, 85.0]], "Khet": [20.0, 55.0]}))
        self.assertEqual((got["parts"][0]["id"], len(got["parts"][0]["inside"])), ("chakki", 4))      # a point that is not in the thing's box is not its point
        self.assertEqual(got["clear"], [[50.0, 10.0], [80.0, 20.0]])                                  # no word stands on the thing that moves
        self.assertEqual(got["flow"], {"what": NEED["flow"], "points": [[10.0, 80.0], [90.0, 85.0]]})

    def test_what_does_not_hold_together_is_named(self):
        def wrong(**change):
            return " | ".join(fj.padho({**GOOD, **change}, NEED, "gaon")[1])
        self.assertIn("Khet: not found", wrong(places=GOOD["places"][:2]))
        self.assertIn("its points do not lie in its box", wrong(parts=[{**GOOD["parts"][0], "box": [0, 0, 5, 5]}]))
        self.assertIn("part Chakki: not found", wrong(parts=[]))
        self.assertIn("flow: no way", wrong(flow=[]))
        self.assertIn("two mills", wrong(wrong="two mills are drawn"))
        self.assertTrue(fj.padho("no answer", NEED, "gaon")[1])

    def test_a_little_out_of_its_place_is_no_fault(self):
        """A good picture was drawn twice and then thrown away for this (job bi7-e, 31 December 2026)."""
        bad = lambda said: fj.padho({**GOOD, "wrong": said}, NEED, "gaon")[1]
        self.assertEqual(bad("The sugarcane lies lower than ordered, and the sugar and rice bowls are farther left than ordered."), [])
        for said in ("The river is missing.", "The mill stands on the wrong side of the river, farther left than ordered.", "Two mills, one higher than ordered.", "A wind mill is shown instead of a hand mill."):
            self.assertEqual(len(bad(said)), 1, said)

    def test_what_the_order_did_not_ask_for_is_no_fault(self):
        # a form's list is made by code from the lines: "zyada", an arrow and the small things that BIE moves stand in it too
        need = {**NEED, "names": [*NEED["names"], "zyada", "Teer"], "parts": ["Chakki", "Teer"], "kahan": {"Nadi": "the river on the left"}}
        row = lambda n, ordered: {"name": n, "seen": False, "ordered": ordered, "points": []}
        part = {"name": "Teer", "seen": False, "ordered": False, "view": "", "looks": "", "box": [], "inside": [], "outside": []}
        got, bad = fj.padho({**GOOD, "places": [*GOOD["places"], row("zyada", False), row("Teer", False)], "parts": [*GOOD["parts"], part]}, need, "gaon")
        self.assertEqual((bad, sorted(got["at"])), ([], ["Chakki", "Khet", "Nadi"]))
        self.assertIn("Teer: not found", fj.padho({**GOOD, "places": [*GOOD["places"], row("zyada", False), row("Teer", True)], "parts": [*GOOD["parts"], part]}, need, "gaon")[1][0])
        self.assertIn("none of its names", fj.padho({**GOOD, "parts": [], "places": [row(n, False) for n in NEED["names"]]}, {**NEED, "parts": []}, "gaon")[1][0])
        self.assertIn("- Nadi = the river on the left\n", fj.poochho(need, "x"))
        named = [{**GOOD["places"][1], "name": "Nadi = the river on the left"}, *GOOD["places"][::2]]
        self.assertEqual(fj.padho({**GOOD, "places": named}, NEED, "gaon")[1], [])

    def test_people_levels_and_a_closer_look(self):
        need = {**NEED, "people": True, "levels": True}
        talk = {"people": [{"face": {"x": 30, "y": 30}, "mouth": {"x": 30, "y": 33}, "voice": "woman"}], "levels": [{"name": "nadi", "y": 80}, {"name": "kuan", "y": 60}]}
        got, bad = fj.padho({**GOOD, **talk}, need, "gaon")
        self.assertEqual((bad, got["people"], got["levels"]), ([], [{"face": [30.0, 30.0], "mouth": [30.0, 33.0], "voice": "woman"}], {"nadi": 80.0, "kuan": 60.0}))
        got, bad = fj.padho(GOOD, need, "gaon")                      # nobody is in it: then nobody speaks from it
        self.assertEqual((bad, "people" in got), (["levels: two are needed"], False))
        got = fj.padho({**GOOD, **talk}, need, "gaon")[0]
        self.assertEqual(fj.andar_se("Chakki paas se", {"dive_from": "Gaon"}, {"Gaon": got}), {"from": {"world": "Gaon", "at": [50.0, 40.0]}})
        self.assertEqual(fj.andar_se("Beej paas se", {"dive_from": "Gaon"}, {"Gaon": got}), {})

    def test_the_question_names_what_the_world_needs(self):
        said = fj.poochho(NEED, "A village by a river")
        for part in ("A village by a river", "- Nadi", "cut out and moved: Chakki", NEED["flow"]):
            self.assertIn(part, said)
        self.assertIn("so parts is []", fj.poochho({**NEED, "parts": [], "flow": ""}, "x"))

    def test_what_one_look_does_not_take_on(self):
        self.assertEqual(fj.seedha(NEED), "")
        self.assertIn("a smell", fj.seedha({**NEED, "air": True}))
        self.assertIn("analogy", fj.seedha({**NEED, "turn_after": "Khet"}))
        self.assertIn("grid", fj.seedha(NEED, True))


class ThroughTheWorlds(unittest.TestCase):
    def test_each_world_has_its_look_and_the_others_are_left_to_the_maker(self):
        asked = []

        class Client:
            def chat(self, model, messages, schema):
                asked.append(messages[0]["content"])
                return {"content": json.dumps(GOOD), "usage": {"input_tokens": 5, "output_tokens": 2}}
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "pictures").mkdir()
            Image.new("RGB", (160, 90)).save(work / "pictures" / "gaon.jpg")
            (work / "shots.json").write_text(json.dumps([{"id": "S1", "world": "Gaon"}, {"id": "S2", "world": "Mela"}, {"id": "S3", "world": "Gaon", "same_as": "S1"}]), encoding="utf-8")
            got = fj.dekho(Client(), "m", work, needs={"Gaon": NEED, "Mela": {**NEED, "air": True}}, pictures={"pictures": [{"id": "gaon", "prompt": "A village", "grid": False}, {"id": "mela", "prompt": "A fair"}], "shots": {"S1": "gaon", "S2": "mela"}})
        self.assertEqual((list(got["worlds"]), got["baaki"], got["usage"]), (["Gaon"], {"Mela": "a smell fills the air"}, {"input_tokens": 5, "output_tokens": 2}))
        self.assertEqual((len(asked), asked[0][1]["type"]), (1, "image"))


if __name__ == "__main__":
    unittest.main()
