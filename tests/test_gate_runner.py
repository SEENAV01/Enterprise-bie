"""The gate's runner (scripts/test_enterprise.py): BIE's own test files run several at once since 31 December 2026, and nothing that is counted may change by it."""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def runner():
    spec = importlib.util.spec_from_file_location("bie_gate_runner", ROOT / "scripts" / "test_enterprise.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SeveralAtOnce(unittest.TestCase):
    FILES = ("tests/test_samay.py", "tests/test_bole_naam_ginti.py", "tests/test_ank_rekha.py")

    def test_the_rows_are_the_same_as_one_after_another(self):
        gate = runner()
        paths = [ROOT / f for f in self.FILES]
        apart = gate.run_all(paths, 3)
        self.assertEqual([r["path"] for r in apart], list(self.FILES))
        self.assertEqual(apart, gate.run_all(paths, 1))
        self.assertTrue(all(r["passed"] and r["tests"] for r in apart), apart)

    def test_a_file_whose_process_dies_is_a_failure_and_is_not_lost(self):
        row = runner().run_apart(ROOT / "tests" / "test_is_not_there.py")
        self.assertEqual((row["passed"], row["errors"], row["tests"]), (False, 1, 0))
        self.assertIn("No tests discovered", row["log"])

    def test_only_bies_own_files_leave_the_process(self):
        gate = runner()
        went = []
        gate.run_apart = lambda p: went.append(p.name) or {"path": p.name}
        gate.run_file = lambda p: {"path": p.name, "here": True}
        rows = gate.run_all([ROOT / "tests" / "audio" / "test_a.py", ROOT / "tests" / "test_b.py", ROOT / "tests" / "imported" / "x" / "tests" / "test_c.py"], 2)
        self.assertEqual((went, [bool(r.get("here")) for r in rows]), (["test_b.py"], [True, False, True]))


if __name__ == "__main__":
    unittest.main()
