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
        self.assertGreaterEqual(c["showable"], 14)             # 5 on 25 December (the rail world); the films of 2.2 and 2.4 brought the graph, the slope, the standing line and the board
        self.assertLessEqual({"914", "915", "919", "932", "933", "920", "925", "931"}, {r["id"] for r in c["rows"] if r["now"] == "hai"})
        self.assertEqual(c["showable"] + c["weak"] + c["partly"] + c["not"], 22)
        self.assertEqual(c["by"], "idea")

    def test_a_kit_built_moves_every_count(self):
        kits = {k["id"]: dict(k) for k in taiyaari.table()["kits"]}
        now = taiyaari.chapter("keph102")["showable"]
        kits["motion_graph"]["state"] = "nahi"
        with mock.patch.object(taiyaari, "kits", return_value=kits):
            c = taiyaari.chapter("keph102")
        self.assertEqual({r["id"] for r in c["rows"] if r["now"] == "nahi"}, {"920", "923", "924", "925", "926", "927", "929", "934"})
        self.assertLess(c["showable"], now)

    def test_a_chapter_read_by_label_says_so(self):
        c = taiyaari.chapter("kech101")
        self.assertEqual((c["read"], c["by"]), (True, "label"))
        with mock.patch.dict(taiyaari.table(), {"labels": {}}):
            self.assertFalse(taiyaari.chapter("kech101")["read"])


class AWholeBook(unittest.TestCase):
    """Navin, 1 January 2027, 13:17: what the book needs is known before the book is begun."""

    def test_biology_is_read_idea_by_idea(self):
        b = taiyaari.book("kebo1")
        self.assertEqual((len(b["chapters"]), b["ideas"], sum(b["states"].values())), (19, 270, 270))
        self.assertEqual({c["by"] for c in b["chapters"]}, {"idea"})
        self.assertEqual([o["whole"] for o in b["order"]], sorted(o["whole"] for o in b["order"]))
        self.assertEqual(b["order"][-1]["whole"], 270)                # with every kit of the list built, every idea can be shown
        self.assertEqual({o["id"] for o in b["order"]}, {k["id"] for k in b["missing_kits"]})

    def test_used_and_not_understood_is_not_whole(self):
        kits = {k["id"]: dict(k, state="hai") for k in taiyaari.table()["kits"]}
        kits["badal"]["state"] = "kachcha"
        kits["jeev_chaal"]["state"] = "nahi"
        with mock.patch.object(taiyaari, "kits", return_value=kits):
            b = taiyaari.book("kebo102")
        self.assertEqual(b["states"]["nahi"], 3)                      # 30 needs both: as far as the worst of them
        self.assertEqual([o["id"] for o in b["order"]], ["badal", "jeev_chaal"])

    def test_every_book_is_read_somehow(self):
        for b in ("keph", "kech", "kegy"):
            self.assertEqual(sum(taiyaari.book(b)["states"].values()), taiyaari.book(b)["ideas"], b)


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
        kits = {k["id"]: dict(k, state="nahi" if k["id"] == "vertical" else k["state"]) for k in taiyaari.table()["kits"]}
        with mock.patch.object(taiyaari, "kits", return_value=kits):
            r = taiyaari.lines(rows, film="h2-1x")
        self.assertEqual((r["lines"], r["lines_missing"], r["lines_half"]), (3, 1, 1))
        self.assertEqual(r["by_kit"][0]["lines"], ["h2-1x:1"])

    def test_the_tool_prints_its_report(self):
        import taiyaari_check
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(taiyaari_check.main(["--chapter", "keph102"]), 0)
        self.assertRegex(out.getvalue(), r"Aaj dikha sakte: \d+ \(9 December ko 3\)")
        with redirect_stdout(out):
            self.assertEqual(taiyaari_check.main(["--book", "kebo1"]), 0)
        self.assertIn("kebo1: 19 chapter, 270 ideas.", out.getvalue())


if __name__ == "__main__":
    unittest.main()
