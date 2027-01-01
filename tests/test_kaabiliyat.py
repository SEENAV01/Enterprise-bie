"""What BIE can show, counted from looks without sound (tools/kaabiliyat.py)."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import kaabiliyat as kb  # noqa: E402


class WhatWasUnderstood(unittest.TestCase):
    def run_(self, at: Path, name: str, haal: dict, dekha="a door"):
        (at / name).mkdir()
        lines = [{"n": n, "kriya": k, "duniya": d} for n, (k, d) in enumerate((("khulna-band", "Ghar"), ("ginna", "Ghar"), ("ginna", "Board"), ("dikhna", "Kahin")), 1)]
        (at / name / "chhaya.json").write_text(json.dumps({"film": "f1", "duniya": [{"naam": "Ghar", "scale": "roz"}, {"naam": "Board", "scale": "abstract"}], "lines": lines}), encoding="utf-8")
        (at / name / "mook.json").write_text(json.dumps({"lines": [{"n": n, "haal": h, "dekha": dekha} for n, h in haal.items()]}), encoding="utf-8")
        return at / name

    def test_a_line_that_is_not_named_was_understood_and_the_weakest_comes_first(self):
        with tempfile.TemporaryDirectory() as tmp:
            got = kb.ginti([kb.film(self.run_(Path(tmp), "a", {1: "ulta", 2: "adhoora"}))] * 5)
        self.assertEqual(got["duniya"], {"roz": [0, 10], "abstract": [5, 5], "apni duniya": [5, 5]})
        self.assertEqual(list(got["kriya"].items()), [("khulna-band", [0, 5]), ("ginna", [5, 10]), ("dikhna", [5, 5])])
        self.assertIn("ginna · roz | 0 | 5 | 0 %", kb.likho(got))

    def test_the_last_look_counts_and_one_that_stood_still_does_not(self):
        import contextlib
        import io
        with tempfile.TemporaryDirectory() as tmp:
            at = Path(tmp)
            runs = [self.run_(at, "a", {1: "ulta"}), self.run_(at, "b", {}), self.run_(at, "c", {n: "adhoora" for n in range(1, 5)}, "khada")]
            (at / "none").mkdir()
            self.assertIsNone(kb.film(runs[2]))
            self.assertIsNone(kb.film(at / "none"))
            out = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(kb.main([*map(str, runs), "--json", str(at / "k.json")]), 0)
            got = json.loads((at / "k.json").read_text(encoding="utf-8"))
        self.assertEqual((got["lines"], got["kriya"]["khulna-band"]), (4, [1, 1]))
        self.assertIn("too few to say", out.getvalue())


if __name__ == "__main__":
    unittest.main()
