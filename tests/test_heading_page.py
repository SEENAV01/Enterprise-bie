"""The page of a heading (tools/heading_page.py, register 2.13): every part of it, as its run left it, and a verdict on each."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from PIL import Image  # noqa: E402

from tools import heading_page  # noqa: E402


class HeadingPage(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.runs = Path(self.tmp.name)
        film = self.runs / "vm-film-a"
        (film / "pictures").mkdir(parents=True)
        Image.new("RGB", (1600, 900), "teal").save(film / "pictures" / "khet.jpg")
        (film / "film.html").write_text("<!doctype html><html><body class='x'><p>film</p></body></html>", encoding="utf-8")
        (film / "film.json").write_text(json.dumps({"title": "AMPHIBOLIC PATHWAY", "shots": [
            {"place": "Khet", "sentences": [{"roman": "Beej mein <b>tel</b> hai."}, {"roman": "Dekho."}]},
            {"place": "Beej", "sentences": [{"roman": "Bas."}]}]}), encoding="utf-8")
        (film / "SUMMARY.json").write_text(json.dumps({"film": "h12-6a", "problems": ["S4 sentence 1: something new"],
                                                       "for_navin": {"ready": False, "unshown": 1}}), encoding="utf-8")
        khel = self.runs / "vm-khel"
        khel.mkdir()
        (khel / "KHEL.html").write_text("<p>khel</p>", encoding="utf-8")

    def test_every_part_is_there_with_its_way_back(self):
        out = self.runs / "page"
        self.assertEqual(heading_page.main(["12.6", "--runs", str(self.runs), "--films", "vm-film-a", "--game", "vm-khel",
                                            "--out", str(out)]), 0)
        page = (out / "index.html").read_text(encoding="utf-8")
        self.assertIn("12.6 · AMPHIBOLIC PATHWAY", page)
        self.assertIn("Khet → Beej", page)
        self.assertIn("Beej mein &lt;b&gt;tel&lt;/b&gt; hai.", page)                       # a run's words are never markup
        self.assertIn("1 line ka drishya nahi", page)
        self.assertEqual(sorted(json.loads((out / "files.json").read_text())), ["parts/film-a.html", "parts/khel.html"])
        for name in ("parts/film-a.html", "parts/khel.html"):
            self.assertIn('href="../index.html"', (out / name).read_text(encoding="utf-8"))
        self.assertIn("<p>film</p>", (out / "parts/film-a.html").read_text(encoding="utf-8"))

    def test_a_part_that_was_not_made_is_not_shown_as_made(self):
        (self.runs / "vm-khel" / "KHEL.html").unlink()
        with self.assertRaises(SystemExit):
            heading_page.gather(self.runs, ["vm-film-a"], "vm-khel")
        with self.assertRaises(SystemExit):
            heading_page.gather(self.runs, ["vm-film-b"])


if __name__ == "__main__":
    unittest.main()
