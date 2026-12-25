"""The readiness check before a chapter's films (Navin, 25 December 2026, 16:55): the books work's ideas against BIE's
kits today, and a chhaya's lines swept for kits BIE lacks (bie/brain/taiyaari.py, tools/taiyaari_check.py)."""
import io
import json
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import taiyaari  # noqa: E402

IDEAS = json.loads((ROOT / "docs" / "vision" / "khaka" / "taiyaari.json").read_text(encoding="utf-8"))


class TheKitTable(unittest.TestCase):
    def test_it_is_whole(self):
        self.assertEqual(taiyaari.problems(), [])

    def test_every_read_chapter_is_read_whole(self):
        for chapter, read in taiyaari.table()["ideas"].items():
            ids = {str(x["id"]) for x in IDEAS if x["chapter"] == chapter}
            self.assertEqual(set(read), ids, chapter)


class Physics2(unittest.TestCase):
    def test_keph102_today(self):
        c = taiyaari.chapter("keph102")
        self.assertEqual((c["ideas"], c["showable_on_9_december"]), (22, 3))
        self.assertEqual(c["showable"], 5)                     # the two trains and the camera on one: the rail world
        self.assertEqual({r["id"] for r in c["rows"] if r["now"] == "hai"}, {"914", "915", "919", "932", "933"})
        self.assertEqual(c["missing_kits"][0]["id"], "motion_graph")    # the graph from the motion model is first
        self.assertEqual(c["showable"] + c["partly"] + c["not"], 22)

    def test_a_kit_built_moves_every_count(self):
        kits = {k["id"]: dict(k) for k in taiyaari.table()["kits"]}
        kits["motion_graph"]["state"] = "hai"
        with mock.patch.object(taiyaari, "kits", return_value=kits):
            c = taiyaari.chapter("keph102")
        self.assertEqual(c["showable"], 7)       # 925 (smooth graphs) and 934 (both trains on one x–t graph)

    def test_a_chapter_not_read_says_so(self):
        c = taiyaari.chapter("kech101")
        self.assertFalse(c["read"])
        self.assertGreater(c["ideas"], 0)


class TheChhayaSwept(unittest.TestCase):
    def test_a_lines_words_call_its_kits(self):
        self.assertEqual(taiyaari.line_kits({"dekhna": "patri ke saath neeli number line, beech mein jhanda (0)"}),
                         ["rail", "number_line"])
        self.assertEqual(taiyaari.line_kits({"dekhna": "gend upar jaaye, chotti par ek pal ruke"}), ["vertical"])
        self.assertNotIn("road", taiyaari.line_kits({"dekhna": "station par ruki gaadi chal pade"}))   # a train
        self.assertEqual(taiyaari.line_kits({"dekhna": "ek laal gola"}), [])

    def test_lines_short_of_a_kit(self):
        rows = [{"n": 1, "dekhna": "gend upar jaaye"}, {"n": 2, "dekhna": "do trainein saath chalein"},
                {"n": 3, "dekhna": "kisaan khet mein khada"}]
        r = taiyaari.lines(rows, film="h2-1x")
        self.assertEqual((r["lines"], r["lines_missing"], r["lines_half"]), (3, 1, 1))
        self.assertEqual(r["by_kit"][0]["lines"], ["h2-1x:1"])

    def test_the_tool_prints_its_report(self):
        import taiyaari_check
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(taiyaari_check.main(["--chapter", "keph102"]), 0)
        self.assertIn("Aaj dikha sakte: 5 (9 December ko 3)", out.getvalue())


if __name__ == "__main__":
    unittest.main()
