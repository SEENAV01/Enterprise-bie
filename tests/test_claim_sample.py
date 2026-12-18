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
                "claims": [{"relation": "move", "claim": "H⁺ travel from the lumen to the stroma"},
                           {"relation": "move", "claim": "H⁺ travel from the intermembrane space to the matrix"}]}]
        one = [{"relation": "move", "thing": "h_plus", "frm": "lumen", "to": "stroma", "negated": False}]
        with patch.object(claim_sample.gyaan, "read", return_value=one):
            got = claim_sample.score(two)
        self.assertEqual(got["relation_presence"]["claims_matched"], 2)            # the old, weaker measure
        self.assertEqual((got["one_to_one"]["matched"], got["one_to_one"]["missed"]), (1, 1))
        self.assertEqual(got["one_to_one"]["precision"], 1.0)
        twice = [{"line": "one movement said twice", "minutes": 0,
                  "claims": [{"relation": "move", "claim": "H⁺ travel from the lumen to the stroma"},
                             {"relation": "move", "claim": "Protons go from the lumen into the stroma again"}]}]
        with patch.object(claim_sample.gyaan, "read", return_value=one):
            self.assertEqual(claim_sample.score(twice)["one_to_one"]["matched"], 1)    # still one record, one credit

    def test_the_real_reader_matches_on_its_own_slots(self):
        filled = [{"line": "Chloroplast mein ATP synthase se H⁺ lumen se stroma tak aate hain.", "minutes": 0,
                   "claims": [{"relation": "move", "claim": "H⁺ go from the lumen to the stroma through ATP synthase"},
                              {"relation": "move", "claim": "Electrons go from PS II to PQ"}]}]
        got = claim_sample.score(filled)["one_to_one"]
        self.assertEqual((got["matched"], got["missed"]), (1, 1))

    def test_every_slot_of_the_proposition_decides_the_credit(self):
        """A correct noun alone earns nothing: endpoints in order, the thing, the carrier, polarity, comparison direction
        and quantity, charge sign, numbers with units. Sentences of our own, not the controls'."""
        cases = [
            ("Mitochondria mein ATP synthase se H⁺ intermembrane space se matrix tak aate hain.", "move",
             ["Protons flow from the intermembrane space into the matrix via ATP synthase."],
             ["Protons flow from the matrix into the intermembrane space via ATP synthase.",
              "Protons flow from the intermembrane space into the matrix via plastoquinone.",
              "Protons never pass from the intermembrane space to the matrix.",
              "Electrons flow from the intermembrane space into the matrix via ATP synthase."]),
            ("Intermembrane space mein H⁺ matrix se zyada hote hain.", "compare",
             ["The intermembrane space holds more H⁺ than the matrix.",
              "The matrix holds fewer protons than the intermembrane space."],
             ["The matrix has more H⁺ than the intermembrane space.",
              "The pH of the intermembrane space is higher than that of the matrix.",
              "The proton potential is higher in the intermembrane space than in the matrix."]),
            ("Proton par positive charge hota hai.", "charge",
             ["A proton carries a positive charge.", "A proton is not negatively charged."],
             ["A proton carries a negative charge."]),
            ("pH mein 3 unit ka fark 1000 guna hai.", "log",
             ["Three pH units mean a 1000-fold change.", "A difference of 3 pH units is a factor of 10³.",
              "3.0 pH units mean 1000 times."],
             ["Three pH units mean a 300-fold change.", "Two pH units mean a 1000-fold change."]),
            ("Mitochondria ki do membranes hoti hain.", "count",
             ["A mitochondrion has two membranes.", "A mitochondrion has 2.0 membranes."],
             ["A mitochondrion has three membranes.", "A mitochondrion is 2 µm across."]),
            ("Electron PQ → b6f jaata hai.", "order",
             ["Cytochrome b6f receives electrons from plastoquinone.", "After PQ, electrons reach b6f."],
             ["Plastoquinone receives electrons from cytochrome b6f.", "PQ comes after b6f."]),
            ("Calvin cycle stroma mein hota hai.", "site",
             ["The Calvin cycle takes place in the stroma."],
             ["The Calvin cycle takes place in the lumen.", "The Calvin cycle does not occur in the stroma."]),
            ("Ek solution ko do hisson mein baantne par pH wahi rehta hai.", "partition",
             ["Dividing a solution into two parts leaves its pH unchanged."],
             ["Dividing a solution into two parts raises its pH."]),
        ]
        for line, rel, right, wrong in cases:
            for claim, want in [(c, 1) for c in right] + [(c, 0) for c in wrong]:
                with self.subTest(claim=claim):
                    got = claim_sample.score([{"line": line, "minutes": 0,
                                               "claims": [{"relation": rel, "claim": claim}]}])
                    self.assertEqual(got["claims_matched"], want)

    def test_astras_controls_still_pass(self):
        """Her nine scoring controls (PR #483 review), kept as public development controls."""
        kept = json.loads((claim_sample.SAMPLE.parent / "scoring_controls_astra.json").read_text(encoding="utf-8"))
        for case in kept["cases"]:
            for claim, want in ((case["correct"], 1), (case["conflicting"], 0)):
                with self.subTest(case=case["name"], want=want):
                    row = {"line": case["line"], "minutes": 0, "claims": [{"relation": case["relation"], "claim": claim}]}
                    self.assertEqual(claim_sample.score([row])["claims_matched"], want)

    def test_unresolved_is_counted_apart_and_never_credited(self):
        row = {"line": "Chloroplast mein ATP synthase se H⁺ lumen se stroma tak aate hain.", "minutes": 0,
               "claims": [{"relation": "move", "claim": "Protons move into the stroma."}]}
        got = claim_sample.score([row])["one_to_one"]
        self.assertEqual((got["matched"], got["unresolved"], got["missed"]), (0, 1, 0))

    def test_a_structured_target_stands_for_words_the_scorer_cannot_read(self):
        line = "Chloroplast mein ATP synthase se H⁺ lumen se stroma tak aate hain."
        target = {"thing": "h_plus", "frm": "lumen", "to": "stroma", "agent": "atp_synthase"}
        words = "Chemiosmosis lets them back."
        for tgt, want in ((target, 1), (dict(target, frm="stroma", to="lumen"), 0), (dict(target, negated=True), 0)):
            row = {"line": line, "minutes": 0, "claims": [{"relation": "move", "claim": words, "target": tgt}]}
            self.assertEqual(claim_sample.score([row])["claims_matched"], want)

    def test_a_relation_label_is_a_candidate_and_support_is_by_frame(self):
        rows = [{"line": "Yeh ek kahani hai.", "minutes": 0, "claims": [
            {"relation": "count", "claim": "A mitochondrion has two membranes."},
            {"relation": "count", "claim": "Light of 680 nm excites PS II."},          # a wavelength, not a count
            {"relation": "site", "claim": "Collagen sits outside the cell."},
            {"relation": "other", "claim": "Leaves are green."}]}]
        got = claim_sample.score(rows)["one_to_one"]
        self.assertEqual((got["claims_annotated"], got["relation_labelled_candidates"], got["labelled_other"],
                          got["frame_supported"]), (4, 3, 1, 1))
        self.assertNotIn("in_scope", got)

    def test_the_count_frames_are_the_readers_own_labels(self):
        import re
        import claim_meaning
        source = (claim_sample.ROOT / "bie" / "brain" / "gyaan.py").read_text(encoding="utf-8")
        self.assertEqual(set(re.findall(r'relation="count", what="([^"]+)"', source)), set(claim_meaning.READER_COUNTS))

    def test_the_scorer_shares_the_readers_names_not_its_patterns(self):
        """So a fault in the reader's grammar is not repeated when the claim is read."""
        source = (claim_sample.ROOT / "tools" / "claim_meaning.py").read_text(encoding="utf-8")
        for used in ("gyaan.read(", "gyaan._mentions(", "gyaan._agent(", "gyaan.UP", "gyaan.DOWN", "gyaan.NEG",
                     "gyaan.PLACE_RE"):
            self.assertNotIn(used, source)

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
