"""The recall sample for an independent annotator (tools/claim_sample.py)."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import claim_sample  # noqa: E402


class RecallSample(unittest.TestCase):
    def test_the_sample_is_the_seeded_one_and_shows_no_reader_output(self):
        kept = json.loads(claim_sample.SAMPLE.read_text(encoding="utf-8"))
        self.assertEqual([r["line"] for r in kept["rows"]], [r["line"] for r in claim_sample.sample()])
        for row in kept["rows"]:
            self.assertEqual(set(row), {"n", "file", "line", "claims", "minutes"})
            self.assertEqual(row["claims"], [])

    def test_recall_counts_silent_lines_as_misses_and_keeps_lines_without_claims_apart(self):
        filled = [
            {"line": "Chloroplast mein ATP synthase se H⁺ lumen se stroma tak aate hain.", "minutes": 1,
             "claims": [{"relation": "move"}]},
            {"line": "Yeh ek kahani hai.", "minutes": 0.5, "claims": []},
            {"line": "Lumen bhar jaata hai to ATP banta hai.", "minutes": 2, "claims": [{"relation": "other"}]},
        ]
        got = claim_sample.score(filled)
        self.assertEqual((got["claims_annotated"], got["claims_matched"], got["recall"]), (2, 1, 0.5))
        self.assertEqual((got["lines_with_claims"], got["silent_lines_with_claims"]), (2, 1))
        self.assertEqual(got["annotation_minutes"], 3.5)


if __name__ == "__main__":
    unittest.main()
