"""Material held back for the Unseen Chapter Challenge (Navin, 16 December 2026; bie/brain/band.py)."""
import gzip
import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from bie.brain import band  # noqa: E402


class HeldBack(unittest.TestCase):
    def test_class_12_ncert_is_held_back_and_class_11_is_not(self):
        for name in ("lebo101.pdf", "books/lech2/lech203.pdf", "ncert-class12-physics-ch1-electric-charges.pdf",
                     "NCERT Class XII Geography", "class-12-biology-ch5"):
            self.assertTrue(band.held_out(name), name)
        for name in ("kebo111.pdf", "keph203", "ncert-class11-biology-ch11-photosynthesis.pdf", "class 12",
                     "level: class 11 and class 12 (NEET)", "kh6-118"):
            self.assertEqual(band.held_out(name), "", name)

    def test_the_two_chapters_bie_had_already_used_are_not_the_unseen_set(self):
        for name in band.ALREADY_USED:
            self.assertEqual(band.held_out(f"chapters/{name}.pdf"), "", name)

    def test_held_back_material_is_refused_outside_the_challenges_own_run(self):
        with mock.patch.dict(os.environ, {band.CHALLENGE: ""}):
            with self.assertRaises(PermissionError):
                band.check("lebo101.pdf")
            band.check("kebo111.pdf")
        with mock.patch.dict(os.environ, {band.CHALLENGE: "1"}):
            band.check("lebo101.pdf")

    def test_nothing_of_it_is_in_bie_today(self):
        names = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
        self.assertEqual([n for n in names if band.held_out(n)], [])
        for path in sorted((ROOT / "bie" / "brain").rglob("*")):
            if path.suffix not in (".json", ".txt", ".gz", ".md") or not path.is_file():
                continue
            raw = path.read_bytes()
            text = (gzip.decompress(raw) if path.suffix == ".gz" else raw).decode("utf-8", "replace")
            self.assertEqual(band.held_out(text), "", str(path.relative_to(ROOT)))

    def test_the_data_bank_keeps_it_for_testing_never_for_training(self):
        import data_bank
        r = data_bank.record("vm-u1-film-lebo105-unseen-brain-studio", [("SUMMARY.json", "a" * 40, 10)], {"film": "lebo105"})
        self.assertEqual((r["use"]["training"], r["use"].get("test_only")), ("no", True))
        self.assertNotIn("test_only", data_bank.record("vm-k18-film-1163b-brain-studio", [], {})["use"])


if __name__ == "__main__":
    unittest.main()
