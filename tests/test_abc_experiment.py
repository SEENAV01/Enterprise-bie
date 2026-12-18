"""The three-approach experiment's case list, variants and scoring (tools/abc_experiment.py)."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import abc_experiment as x  # noqa: E402

SCRIPT = {"chapter_title": "t", "parts": [
    {"section": "11.6.2", "points": [{"id": "11.6.2-k1", "says": ["Kuch aur."]}]},
    {"section": "11.6.3", "points": [
        {"id": "11.6.3-k1", "says": ["Mitochondria ki do membranes hoti hain.", "Lumen ka pH stroma se kam hai."]},
        {"id": "11.6.3-k2", "says": ["Calvin cycle stroma mein hota hai."]}]}]}
FILM = {"shots": [{"sentences": [{"roman": "Mitochondria ki do membranes hoti hain."},
                                 {"roman": "Lumen ka pH stroma se kam hai."}]},
                  {"sentences": [{"roman": "Calvin cycle stroma mein hota hai."}]}]}
MISTAKES = {"mistakes": [
    {"id": "m1", "film": "f", "at": "0.0", "find": "do", "replace": "teen", "family": "unseen", "kind": "count"},
    {"id": "m2", "film": "f", "at": "0.1", "find": "kam", "replace": "zyada", "family": "seen", "kind": "compare"},
    {"id": "m3", "film": "f", "at": "1.0", "find": "stroma mein", "replace": "lumen mein", "family": "unseen", "kind": "site"},
    {"id": "m4", "film": "f", "at": "0.1", "find": "kam hai", "replace": "kam hota hai", "family": "neutral", "kind": "n"}]}


class Experiment(unittest.TestCase):
    def setUp(self):
        self.cases = x.cases(SCRIPT, MISTAKES, {"f": FILM})

    def test_each_mistake_lands_in_the_script_line_its_film_speaks(self):
        self.assertEqual([c["line"] for c in self.cases], ["11.6.3-k1.1", "11.6.3-k1.2", "11.6.3-k2.1", "11.6.3-k1.2"])
        self.assertEqual(self.cases[0]["changed"], "Mitochondria ki teen membranes hoti hain.")
        self.assertEqual([c["error"] for c in self.cases], [True, True, True, False])

    def test_variants_place_every_case_once_and_never_two_in_one_line(self):
        groups = x.variants(self.cases, size=5)
        self.assertEqual(sorted(i for g in groups for i in g), ["m1", "m2", "m3", "m4"])
        line = {c["id"]: c["line"] for c in self.cases}
        for g in groups:
            self.assertLessEqual(len(g), 5)
            self.assertEqual(len({line[i] for i in g}), len(g))
        self.assertEqual(groups, x.variants(self.cases, size=5))                   # seeded: the same every time

    def test_a_variant_changes_only_its_lines_and_keeps_only_the_heading(self):
        got = x.heading_script(SCRIPT, {"11.6.3-k2.1": "Calvin cycle lumen mein hota hai."})
        self.assertEqual([p["section"] for p in got["parts"]], ["11.6.3"])
        self.assertEqual(got["parts"][0]["points"][1]["says"], ["Calvin cycle lumen mein hota hai."])
        self.assertEqual(SCRIPT["parts"][1]["points"][1]["says"], ["Calvin cycle stroma mein hota hai."])  # untouched
        with self.assertRaises(ValueError):
            x.heading_script(SCRIPT, {"11.6.3-k9.1": "nahi hai"})

    def test_a_flags_a_new_contradiction_and_approves_only_with_support(self):
        self.assertEqual(x.a_verdict(self.cases[0]["original"], self.cases[0]["changed"]), "flag")
        self.assertEqual(x.a_verdict(self.cases[0]["original"], self.cases[0]["original"]), "approve")
        self.assertEqual(x.a_verdict("Yeh ek kahani hai.", "Yeh ek lambi kahani hai."), "silent")
        self.assertEqual(x.a_text_layer("pH ka har ek number das guna fark hai.", "pH ka har ek number do guna fark hai."),
                         "flag")                                  # a frame the reader's records do not hold

    def test_c_credits_a_science_flag_on_the_changed_line_only_when_the_baseline_had_none(self):
        record = {"cases": self.cases, "variants": {"v1": ["m1", "m2"], "v2": ["m3", "m4"]}, "lines": 3}
        review = lambda *pairs: {"headings": {"11.6.3": {"findings": [{"line": ln, "kind": k} for ln, k in pairs]}}}
        reviews = {"v1": review(("11.6.3-k1.1", "wrong"), ("11.6.3-k1.2", "wrong")),
                   "v2": review(("11.6.3-k2.1", "unclear"))}
        base = review(("11.6.3-k1.2", "misleading"))
        got = x.c_verdicts(record, reviews, base)
        self.assertEqual(got, {"m1": "flag", "m2": "other", "m3": "other", "m4": "silent"})
        self.assertEqual(x.c_verdicts(record, {"v1": reviews["v1"]})["m3"], "not_run")
        t = x.tally(record, got, 6)
        self.assertEqual((t["errors"], t["detected"], t["false_approvals"], t["false_alarms"]), (3, 1, 2, 0))

    def test_b_reads_the_writers_daave_on_the_changed_line_and_b_with_c_follows_its_fixed_rule(self):
        record = {"cases": self.cases, "variants": {"v1": ["m1", "m2"], "v2": ["m3", "m4"]}, "lines": 3}
        film = lambda texts, rows: {"lines": texts, "tags": {"lines": rows}}
        v1 = {"films": {"h": film(["Mitochondria ki teen membranes hoti hain.", "Lumen ka pH stroma se zyada hai."], [
            {"n": 1, "daave": [{"relation": "count", "value": 3, "counted": "membranes", "per": "mitochondria"}]},
            {"n": 2, "daave": []}])}}
        got = x.b_verdicts(record, {"v1": v1})
        self.assertEqual(got, {"m1": "flag", "m2": "silent", "m3": "not_run", "m4": "not_run"})
        c = {"m1": "silent", "m2": "flag", "m3": "not_run", "m4": "not_run"}
        self.assertEqual(x.combined(got, c), {"m1": "flag", "m2": "flag", "m3": "not_run", "m4": "not_run"})
        self.assertEqual(x.combined({"a": "approve"}, {"a": "silent"}), {"a": "approve"})
        self.assertEqual(x.combined({"a": "approve"}, {"a": "other"}), {"a": "unresolved"})
        self.assertEqual(x.coverage({"v1": v1})["lines_with_daave"], 1)

    def test_b_finds_the_changed_sentence_when_the_film_splits_a_script_line(self):
        case = {"id": "s", "line": "k1.1", "error": True, "family": "unseen",
                "original": "Mitochondria ki do membranes hoti hain. Yeh sach hai.",
                "changed": "Mitochondria ki teen membranes hoti hain. Yeh sach hai."}
        bundle = {"films": {"h": {"lines": ["Mitochondria ki teen membranes hoti hain.", "Yeh sach hai."], "tags": {"lines": [
            {"n": 1, "daave": [{"relation": "count", "value": 3, "counted": "membranes", "per": "mitochondria"}]},
            {"n": 2, "daave": []}]}}}}
        self.assertEqual(x.b_verdicts({"cases": [case], "variants": {"v1": ["s"]}}, {"v1": bundle}), {"s": "flag"})


class Freeze(unittest.TestCase):
    def test_the_methods_are_frozen_before_the_held_out_run(self):
        import json
        frozen = json.loads(x.FROZEN.read_text(encoding="utf-8"))
        self.assertEqual(sorted(frozen["methods"]), sorted(x.METHODS))
        now = x.frozen_state()
        self.assertEqual(x.changed_since_freeze(now, {"methods": now}), [])
        moved = dict(now, **{"bie/brain/daave.py": "0" * 64})
        self.assertEqual(x.changed_since_freeze(moved, {"methods": now}), ["bie/brain/daave.py"])
        self.assertEqual(x.changed_since_freeze(now, {}), list(x.METHODS))     # no freeze: nothing counts as frozen


if __name__ == "__main__":
    unittest.main()
