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
        self.assertEqual(got["claims_annotated"], 2)
        self.assertEqual((got["relation_presence"]["claims_matched"], got["relation_presence"]["recall"]), (1, 0.5))
        self.assertEqual((got["lines_with_claims"], got["silent_lines_with_claims"]), (2, 1))
        self.assertEqual(got["annotation_minutes"], 3.5)

    def test_one_record_never_earns_credit_for_two_claims(self):
        """Astra (18 December 2026): one extracted movement got credit for two distinct movements."""
        from unittest.mock import patch
        two = [{"line": "two movements", "minutes": 0,
                "claims": [{"relation": "move", "claim": "A travels from X to Y"},
                           {"relation": "move", "claim": "B travels from P to Q"}]}]
        one = [{"relation": "move", "frm": "X", "to": "Y", "what": "A"}]
        with patch.object(claim_sample.gyaan, "read", return_value=one):
            got = claim_sample.score(two)
        self.assertEqual(got["relation_presence"]["claims_matched"], 2)            # the old, weaker measure
        self.assertEqual((got["one_to_one"]["matched"], got["one_to_one"]["missed"]), (1, 1))
        self.assertEqual(got["one_to_one"]["precision"], 1.0)
        twice = [{"line": "one movement said twice", "minutes": 0,
                  "claims": [{"relation": "move", "claim": "A travels from X to Y"},
                             {"relation": "move", "claim": "A goes from X to Y again"}]}]
        with patch.object(claim_sample.gyaan, "read", return_value=one):
            self.assertEqual(claim_sample.score(twice)["one_to_one"]["matched"], 1)    # still one record, one credit

    def test_the_real_reader_matches_on_its_own_slots(self):
        filled = [{"line": "Chloroplast mein ATP synthase se H⁺ lumen se stroma tak aate hain.", "minutes": 0,
                   "claims": [{"relation": "move", "claim": "H⁺ go from the lumen to the stroma through ATP synthase"},
                              {"relation": "move", "claim": "Electrons go from PS II to PQ"}]}]
        got = claim_sample.score(filled)["one_to_one"]
        self.assertEqual((got["matched"], got["missed"]), (1, 1))

    def test_the_second_sample_is_held_out_and_blank_and_the_first_is_kept_as_development(self):
        first = json.loads(claim_sample.SAMPLE.read_text(encoding="utf-8"))
        second = json.loads((claim_sample.SAMPLE.parent / "recall_sample_2.json").read_text(encoding="utf-8"))
        again = claim_sample.sample(seed=second["seed"], exclude=tuple(r["line"] for r in first["rows"]))
        self.assertEqual([r["line"] for r in second["rows"]], [r["line"] for r in again])
        self.assertTrue(all(r["claims"] == [] for r in second["rows"]))
        dev = json.loads((claim_sample.SAMPLE.parent / "recall_sample_astra_dev.json").read_text(encoding="utf-8"))
        self.assertEqual([r["line"] for r in dev["rows"]], [r["line"] for r in first["rows"]])

    def test_a_held_out_sample_never_repeats_a_line(self):
        first = [r["line"] for r in claim_sample.sample()]
        second = claim_sample.sample(seed=claim_sample.SEED + 1, exclude=tuple(first))
        self.assertFalse(set(first) & {r["line"] for r in second})


if __name__ == "__main__":
    unittest.main()
