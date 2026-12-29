"""A game carries its letters with it and asks no other site for anything (rule TG-45; bie/brain/aksar.py)."""
import re
import unittest
from pathlib import Path

from bie.brain import aksar

KHEL = Path(aksar.__file__).resolve().parent / "khel"


class ItsLetters(unittest.TestCase):
    def test_both_faces_go_with_the_page_and_their_licence_is_kept(self):
        page = aksar.bharo("<style>/*__FONT__*/</style>")
        self.assertEqual(len(re.findall(r"@font-face", page)), 2)
        self.assertLess(len(page), 120_000)
        for _, name in aksar.MUKH:
            self.assertIn("SIL OPEN FONT LICENSE", (aksar.GHAR / f"OFL-{name}.txt").read_text(encoding="utf-8").upper())
        with self.assertRaises(ValueError):
            aksar.bharo("<style></style>")

    def test_no_game_of_bie_asks_another_site(self):
        for path in sorted(KHEL.glob("*.html")):
            text = path.read_text(encoding="utf-8")
            self.assertEqual([u for u in re.findall(r"https?://[^\s\"')<]+", text) if "w3.org" not in u], [], path.name)
            self.assertEqual(text.count(aksar.NISHAN), 1, path.name)


if __name__ == "__main__":
    unittest.main()
