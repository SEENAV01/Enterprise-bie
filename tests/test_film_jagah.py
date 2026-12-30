"""A film picture's places by one look (tools/film_jagah.py): the question, what is read of the answer, and what stays the maker's. The client is a stand-in; no picture is looked at."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import film_jagah as fj  # noqa: E402

NEED = {"names": ["Chakki", "Nadi", "Khet"], "people": False, "parts": ["Chakki"], "levels": False, "air": False, "flow": "paani nadi mein neeche bahe", "dive_from": "", "turn_after": ""}
P = lambda *q: [{"x": x, "y": y} for x, y in q]
GOOD = {"kind": "photo", "wrong": "", "places": [{"name": "Chakki", "seen": True, "points": P((50, 40))}, {"name": "Nadi", "seen": True, "points": P((10, 80), (40, 82), (90, 85))}, {"name": "Khet", "seen": True, "points": P((20, 55))}],
        "parts": [{"name": "Chakki", "seen": True, "view": "front", "looks": "a round grey stone", "box": [40, 30, 60, 50], "inside": P((50, 40), (45, 40), (55, 41), (50, 34), (80, 40)), "outside": P((38, 40), (62, 40))}],
        "flow": P((10, 80), (90, 85)), "clear": P((50, 10), (80, 20), (50, 42))}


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

    def test_the_question_names_what_the_world_needs(self):
        said = fj.poochho(NEED, "A village by a river")
        for part in ("A village by a river", "- Nadi", "cut out and moved: Chakki", NEED["flow"]):
            self.assertIn(part, said)
        self.assertIn("so parts is []", fj.poochho({**NEED, "parts": [], "flow": ""}, "x"))

    def test_what_one_look_does_not_take_on(self):
        self.assertEqual(fj.seedha(NEED), "")
        self.assertIn("people", fj.seedha({**NEED, "people": True}))
        self.assertIn("another world", fj.seedha({**NEED, "dive_from": "Khet"}))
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
            got = fj.dekho(Client(), "m", work, needs={"Gaon": NEED, "Mela": {**NEED, "people": True}}, pictures={"pictures": [{"id": "gaon", "prompt": "A village", "grid": False}, {"id": "mela", "prompt": "A fair"}], "shots": {"S1": "gaon", "S2": "mela"}})
        self.assertEqual((list(got["worlds"]), got["baaki"], got["usage"]), (["Gaon"], {"Mela": "its people speak"}, {"input_tokens": 5, "output_tokens": 2}))
        self.assertEqual((len(asked), asked[0][1]["type"]), (1, "image"))


if __name__ == "__main__":
    unittest.main()
