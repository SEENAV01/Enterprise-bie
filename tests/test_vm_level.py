"""A job carries Navin's answer to a level stop (tools/codex_vm.py "level"; Navin, 24 December 2026, his security yes)."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for one in (str(ROOT), str(ROOT / "tools")):
    if one not in sys.path:
        sys.path.insert(0, one)

import codex_vm  # noqa: E402

JOB = {"job": codex_vm.JOB_SCHEMA, "id": "ph1b-motion-understand", "section": "understand",
       "source": "https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/blindtest-inputs/chapters/x.pdf",
       "course": "title=2. Motion in a Straight Line;subject=Physics", "maker": "codex", "reviewer": "codex",
       "reviewer_model": "same", "level": "neet_11_12"}


class Level(unittest.TestCase):
    def test_the_answer_reaches_the_reading_run_and_is_trusted(self):
        cmd = codex_vm.argv(codex_vm.validate(dict(JOB)), Path("/tmp/out"), python="py")
        self.assertEqual(cmd[cmd.index("--level") + 1], "neet_11_12")
        self.assertIn("--trust-level", cmd)

    def test_no_answer_no_trust(self):
        job = {k: v for k, v in JOB.items() if k != "level"}
        self.assertNotIn("--trust-level", codex_vm.argv(codex_vm.validate(job), Path("/tmp/out"), python="py"))

    def test_only_a_known_level_and_only_where_a_book_is_read(self):
        self.assertEqual(set(codex_vm.LEVELS), {"school", "neet_11_12", "upsc_pcs", "revision"})
        for bad in (dict(JOB, level="pro"), dict(JOB, level="neet_11_12 --fake"), dict(JOB, level=""),
                    dict(JOB, section="image", prompts="https://example.org/p.json"),
                    {**{k: v for k, v in JOB.items() if k not in ("source",)}, "section": "studio", "stage": "naksha",
                     "from_run": "https://example.org/run"}):
            with self.subTest(bad):
                with self.assertRaises(codex_vm.JobError):
                    codex_vm.validate(bad)


if __name__ == "__main__":
    unittest.main()
