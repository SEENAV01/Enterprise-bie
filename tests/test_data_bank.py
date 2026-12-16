"""The data bank's index (books part 5; tools/data_bank.py): one record per run, its verdict, its use, kept private."""
import gzip
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import data_bank  # noqa: E402

SUMMARY = {"schema": "bie.studio-run/1", "section": "studio", "stage": "film", "status": "needs_fix", "brain": "claude",
           "model": "opus, effort xhigh", "maker": "claude", "cost": {"total_inr": 0.0}, "minutes": 18.3,
           "usage": {"input_tokens": 0, "output_tokens": 0}, "problems": ["9 shots cut instead of diving", "x"],
           "film": "h11-6-3b",
           "chhaya": {"from": "https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/blindtest-results/runs/"
                              "vm-ch4-chhaya-1163-six-story-brain-studio"},
           "resumed": {"from": "https://raw.githubusercontent.com/SEENAV01/Enterprise-bie/blindtest-results/runs/"
                               "vm-k17-film-1163b-k16-seekh-brain-studio"},
           "tools": {"python": "/var/lib/bie/voice-venv/bin/python"}}
FILES = [("SUMMARY.json", "a" * 40, 11818), ("film.mp4", "b" * 40, 15536336), ("pictures/baandh.png", "c" * 40, 90000),
         ("film.html", "d" * 40, 5360177)]


class OneRecordPerRun(unittest.TestCase):
    def test_a_run_becomes_one_clean_record(self):
        r = data_bank.record("vm-k18-film-1163b-k17-frame-brain-studio", FILES, SUMMARY)
        self.assertEqual(r["schema"], "bie.data-bank/1")
        self.assertEqual(r["where"], "blindtest-results:runs/vm-k18-film-1163b-k17-frame-brain-studio")
        self.assertEqual((r["what"]["stage"], r["what"]["subject"], r["status"], r["problems"]), ("film", "h11-6-3b",
                                                                                                  "needs_fix", 2))
        self.assertEqual((r["maker"]["brain"], r["cost_inr"], r["minutes"]), ("claude", 0.0, 18.3))
        self.assertEqual(r["came_from"], ["vm-ch4-chhaya-1163-six-story-brain-studio",
                                          "vm-k17-film-1163b-k16-seekh-brain-studio"])     # the chain back
        self.assertEqual(r["files"]["by_kind"], {"film": 1, "data": 1, "page": 1, "picture": 1})
        self.assertEqual(r["content"][0], {"path": "SUMMARY.json", "blob": "a" * 40, "bytes": 11818})
        self.assertNotIn("/var/lib/bie", json.dumps(r))      # the summary's other fields (paths, logins) stay out

    def test_no_run_is_for_training_until_navin_decides_and_a_voice_is_marked(self):
        r = data_bank.record("vm-kh6-khel-118-v2-brain-studio", FILES + [("voices/l1.wav", "e" * 40, 9000)], None)
        self.assertEqual(r["use"]["training"], "no")
        self.assertEqual((r["status"], r["what"]["section"]), ("no summary", "studio"))
        self.assertTrue(any("Navin's own" in m for m in r["marks"]))
        self.assertTrue(any("fake provider" in m for m in data_bank.record("x", [], {"fake": True})["marks"]))


class NavinsVerdicts(unittest.TestCase):
    def test_a_locked_output_gives_its_runs_his_words(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.json.gz").write_bytes(gzip.compress(json.dumps({
                "source": "VM job k18-film-1163b-k17-frame (blindtest-results:runs/vm-k18-film-1163b-k17-frame-"
                          "brain-studio): the form by code from the chhaya of job ch4",
                "accepted": "Navin, 10 December 2026, 19:02: 'film b behtar hai passed'"}).encode()))
            (Path(d) / "b.json.gz").write_bytes(gzip.compress(json.dumps({"passed": {
                "what": "BIE's own game of NCERT Biology 11.8 (job kh6, Rs 0)", "when": "2026-12-14", "who": "Navin",
                "words": "yeh game passed hai"}}).encode()))
            (Path(d) / "c.json").write_text(json.dumps({"source": "job3"}))            # no verdict: not linked
            got = data_bank.verdicts(Path(d), runs=["vm-kh6-khel-118-v2-brain-studio", "vm-ch4-chhaya-1163-six-story-"
                                                    "brain-studio", "vm-kh60-other-brain-studio"])
        self.assertEqual(sorted(got), ["vm-k18-film-1163b-k17-frame-brain-studio", "vm-kh6-khel-118-v2-brain-studio"])
        self.assertIn("film b behtar hai passed", got["vm-k18-film-1163b-k17-frame-brain-studio"]["words"])
        self.assertEqual(got["vm-kh6-khel-118-v2-brain-studio"]["words"], "Navin, 2026-12-14: 'yeh game passed hai'")

    def test_the_real_locked_outputs_name_their_runs(self):
        got = data_bank.verdicts(runs=["vm-kh6-khel-118-v2-brain-studio"])
        for run in ("vm-k18-film-1163b-k17-frame-brain-studio", "vm-b2-film-1163d-fresh2-brain-studio",
                    "vm-kh6-khel-118-v2-brain-studio", "vm-studio-photosynthesis-q14-learned-brain-studio"):
            self.assertEqual(got[run]["by"], "Navin", run)
        self.assertNotIn("vm-ch4-chhaya-1163-six-story-brain-studio", got)              # k18's input, not k18


class ThePrivateBank(unittest.TestCase):
    def test_the_index_is_never_written_inside_the_public_repository(self):
        self.assertFalse(data_bank.outside_repo(ROOT / "tests" / "bank.jsonl"))
        self.assertTrue(data_bank.outside_repo(Path(tempfile.gettempdir()) / "bank.jsonl"))
        with self.assertRaises(SystemExit):
            data_bank.index(ROOT / "bank.jsonl")

    def test_the_summary_counts(self):
        records = [data_bank.record("a", FILES, SUMMARY), data_bank.record("b", [], None)]
        s = data_bank.summary(records)
        self.assertEqual((s["runs"], s["with_summary"], s["training_yes"], s["chained"]), (2, 1, 0, 1))
        self.assertEqual(s["by_kind"], {"film": 1, "other": 1})


if __name__ == "__main__":
    unittest.main()
