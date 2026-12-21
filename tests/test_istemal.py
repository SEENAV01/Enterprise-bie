"""BIE's istemal register (tools/istemal.py; Navin, 21 December 2026, 12:11: "kya fayda ... jab wo use hi na kare system
jab unki jarurat ho"): each VM job records the BIE functions its process ran, and the register reads those records."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import istemal  # noqa: E402


@unittest.skipUnless(hasattr(sys, "monitoring"), "sys.monitoring needs Python 3.12")
class WhatRan(unittest.TestCase):

    def test_a_function_called_is_recorded_once_and_one_never_called_is_not(self):
        from bie.brain import chhaya_film
        trace = istemal.Trace()
        self.assertTrue(trace.start())
        for _ in range(3):
            chhaya_film.norm("PS I (P 700)")
        rec = trace.stop()
        ran = rec["ran"].get("bie/brain/chhaya_film.py") or []
        self.assertIn("norm", ran)
        self.assertNotIn("keep_shots", ran)
        self.assertEqual(ran.count("norm"), 1)
        self.assertFalse(any(f.startswith("tests/") for f in rec["ran"]))      # the tests' own code is not production
        self.assertEqual(rec["how"], "sys.monitoring")

    def test_a_job_leaves_its_record_in_its_out_folder_even_when_it_stops(self):
        from bie.brain import chhaya_film
        with tempfile.TemporaryDirectory() as tmp:
            def main():
                chhaya_film.bare("PS I (P 700)")
                raise SystemExit(1)
            with mock.patch.object(sys, "argv", ["vm_claude.py", "film", "--out", tmp]):
                with self.assertRaises(SystemExit):
                    istemal.traced(main)
            rec = json.loads((Path(tmp) / istemal.RUN_FILE).read_text(encoding="utf-8"))
            self.assertEqual(rec["stage"], "film")
            self.assertEqual(rec["entry"], "vm_claude.py")
            self.assertIn("bare", rec["ran"]["bie/brain/chhaya_film.py"])
            self.assertIsNone(sys.monitoring.get_tool(4))                     # the tool id is given back


class TheRegister(unittest.TestCase):

    def test_it_counts_what_ran_against_what_is_defined(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / "vm-x-film"
            run.mkdir()
            (run / istemal.RUN_FILE).write_text(json.dumps({"stage": "film", "ran": {
                "bie/brain/chhaya_film.py": ["norm", "Writer.shots", "Writer.shots.<locals>.half"]}}), encoding="utf-8")
            reg = istemal.register(istemal.runs_of([run, Path(tmp) / "no-record-here"]))
        self.assertEqual(reg["runs"], [{"run": "vm-x-film", "stage": "film"}])
        row = next(r for r in reg["modules"] if r["file"] == "bie/brain/chhaya_film.py")
        self.assertEqual(row["ran"], ["Writer.shots", "norm"])
        self.assertEqual(row["ran_in"], ["film"])
        self.assertGreater(row["functions"], 50)
        never = next(r for r in reg["modules"] if r["file"] == "bie/brain/naam.py")
        self.assertEqual(never["ran"], [])
        text = istemal.markdown(reg)
        self.assertIn("never ran in a recorded run", text)
        self.assertIn("`naam.py`", text.split("## bie/brain files that ran")[0])

    def test_every_vm_job_process_is_traced(self):
        for name in ("vm_claude.py", "vm_studio.py"):
            self.assertIn("istemal.traced(main)", (ROOT / "tools" / name).read_text(encoding="utf-8"), name)


if __name__ == "__main__":
    unittest.main()
