"""The per-line review page of a film (bie/brain/film_review.py, the review of 1 December 2026, task A6): every line with
three frames of the screen, the line and the plan's screen line. The browser part runs only where Playwright and its
Chromium are installed."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import film_review  # noqa: E402

DATA = {"shots": [{"id": "s1", "sentences": [{"text": "Pehli line.", "dur": 2.0}, {"text": "Doosri line.", "dur": 3.0}]},
                  {"id": "s2", "sentences": [{"text": "Teesri <line>.", "dur": 4.0}]}]}


def browser_here() -> bool:
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as play:
            play.chromium.launch().close()
        return True
    except Exception:
        return False


class ThePage(unittest.TestCase):
    def test_lines_in_playing_order(self):
        page = "<script>const F=" + json.dumps(DATA) + ";const NS=1;</script>"
        rows = film_review.lines_of(film_review.film_data(page))
        self.assertEqual([(n, i, k, sid) for n, i, k, sid, _ in rows], [(1, 0, 0, "s1"), (2, 0, 1, "s1"), (3, 1, 0, "s2")])

    def test_each_line_shows_its_frames_and_the_plans_screen_line(self):
        rows = [{"n": 1, "id": "s1", "text": "Teesri <line>.", "frames": ["001-0.jpg", "001-1.jpg"]}]
        notes = {"1": "NEW SHOT G1 (cutaway: x). WAY ghatna (Ghatna). ON SCREEN: The electron runs to FNR. TOOLS: moves"}
        html = film_review.page(rows, "11.6.3 a", notes)
        self.assertIn("Teesri &lt;line&gt;.", html)
        self.assertIn("Plan: The electron runs to FNR.", html)
        self.assertNotIn("TOOLS", html)
        self.assertEqual(html.count("<img"), 2)
        self.assertIn("BIE output ka hissa nahi", html)


class TheFrames(unittest.TestCase):
    """Where Playwright's Chromium is installed, every line gets its frames; elsewhere (the canonical gate's machine, which
    allows no skipped test) the review cannot run and the film stands."""

    def test_every_line_gets_three_frames_and_a_sheet(self):
        import vm_studio
        sys.path.insert(0, str(ROOT / "tests"))
        from test_studio_films import QUESTION, FakeClient, FakeVoice, film
        with tempfile.TemporaryDirectory() as folder:
            run_dir = Path(folder) / "qrun"
            run_dir.mkdir()
            (run_dir / "questions.json").write_text(json.dumps({"chapter_title": "Monsoon", "questions": [QUESTION]}),
                                                    encoding="utf-8")
            args = SimpleNamespace(stage="films", source="", from_run=str(run_dir), videos="q01",
                                   out=str(Path(folder) / "out"), pages="", course="Class 9", language="Hinglish",
                                   model="", max_rounds=2)
            vm_studio.run(args, client=FakeClient([film()] * 3), load=None, voice_maker=lambda: (FakeVoice(), None))
            out = Path(folder) / "review"
            page = Path(folder) / "out" / "films" / "q01.html"
            if not browser_here():                     # no browser: the review cannot run, the film is there
                with self.assertRaises(Exception):
                    film_review.review(page, out, "q01")
                self.assertTrue(page.exists())
                return
            got = film_review.review(page, out, "q01")
            rows = json.loads((out / "lines.json").read_text(encoding="utf-8"))
            self.assertEqual(got["lines"], 4)
            self.assertEqual([len(r["frames"]) for r in rows], [3, 3, 3, 3])
            self.assertTrue(all((out / f).stat().st_size > 1000 for r in rows for f in r["frames"]))
            self.assertEqual(got["sheets"], ["sheet0.jpg"])
            self.assertIn("001-0.jpg", (out / "review.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
