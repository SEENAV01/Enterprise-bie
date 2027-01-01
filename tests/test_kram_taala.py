"""The lock on the order of work: a change that is not of the open stage is refused, with the reason."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import kram_taala as K  # noqa: E402

D = {"schema": "bie.khula/1", "khula": 1, "haan": "Navin", "saath": {"Records": "", "Astra Kaam": "", "Gate": ""}}


class Taala(unittest.TestCase):
    def test_only_the_open_stage(self):
        self.assertEqual(K.roko("Stage 1: the light falls on the leaf", ["bie/brain/a.py"], D), "")
        self.assertIn("stage 5 is not open", K.roko("Stage 5: the periodic table", ["bie/brain/a.py"], D))
        self.assertIn("stage 11 is not open", K.roko("Stage 11: x", [], D))

    def test_a_title_without_a_work_is_refused(self):
        self.assertIn("names no work", K.roko("Tools for Chemistry", ["bie/brain/a.py"], D))
        self.assertIn("names no work", K.roko("A Stage 1 thing", ["bie/brain/a.py"], D))

    def test_what_may_go_beside_it(self):
        self.assertEqual(K.roko("Astra Kaam 42: the tutor's changes", ["bie/brain/a.py"], D), "")
        self.assertEqual(K.roko("Gate: a test needs scipy", ["tests/a.py"], D), "")
        self.assertEqual(K.roko("Records: a verdict", ["docs/roadmap/STATUS.md"], D), "")

    def test_records_carry_no_code(self):
        self.assertIn("bie/brain/a.py", K.roko("Records: a verdict", ["docs/roadmap/STATUS.md", "bie/brain/a.py"], D))
        self.assertIn("no file was named", K.roko("Records: a verdict", [], D))

    def test_the_file_itself(self):
        d = K.padho(); self.assertGreaterEqual(d["khula"], 0)
        for b in d["baad"]: self.assertEqual(sorted(b), ["din", "kisne", "kya"])
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "k.json"; p.write_text(json.dumps({**D, "haan": ""}))
            with self.assertRaises(ValueError): K.padho(p)


if __name__ == "__main__":
    unittest.main()
