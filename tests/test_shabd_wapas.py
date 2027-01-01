"""A word that made way for the edge of the screen while the camera was near goes back to its place when the camera does (11.10.4 b line 5, rehearsal of 1 January 2027: a thought's words lay below their cloud)."""
import tempfile
import unittest
from pathlib import Path

from bie.brain import studio_film
from tests.test_screen_words import png

ROOT = Path(__file__).resolve().parents[1]


class ItGoesBack(unittest.TestCase):
    def test_when_the_camera_goes_back(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("playwright is not installed")
        lines = [{"text": t, "roman": t, "en": t, "dur": d, "zoom": z} for t, d, z in (("Paas se dekho", 4, {"x": 50, "y": 60, "scale": 1.5}), ("Ab poora dekho", 30, {"x": 50, "y": 50, "scale": 1}))]
        lines[0]["sketch"] = [{"id": "s1", "kind": "text", "points": [[50, 12]], "text": "soch ke shabd", "style": "ink", "on": "", "at": 0}]
        shots = [{"id": "S1", "img": png(64, 36, lambda x, y: (120, 90, 60)), "parts": [], "sentences": lines}]
        page = studio_film.html({"shots": shots, "kit": studio_film.kit_for(shots)}, (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as play:
            at = Path(tmp) / "film.html"
            at.write_text(page, encoding="utf-8")
            try:
                browser = play.chromium.launch()
            except Exception as exc:
                self.skipTest(f"no browser: {type(exc).__name__}")
            tab = browser.new_page(viewport={"width": 1280, "height": 860})
            tab.goto(at.as_uri())
            tab.wait_for_function("!!window.BIEFilm", timeout=60000)
            where = "(()=>{const q=document.querySelector('g.skg text.skt'),s=document.getElementById('stage').getBoundingClientRect(),r=q.getBoundingClientRect();return [+q.dataset.dy||0,r.top-s.top]})()"
            tab.evaluate("()=>{playing=true;show(0,0);}")
            tab.wait_for_function("document.querySelector('g.skg text.skt')", timeout=10000)
            tab.wait_for_timeout(2500)
            moved, top = tab.evaluate(where)
            self.assertGreater(moved, 1)                                                  # near: it would be cut off, and came down into the picture
            self.assertGreater(top, 0)
            tab.wait_for_function("lineOf(si,ki)===2", timeout=20000)                     # the film goes on by itself
            tab.wait_for_timeout(2500)
            self.assertLess(abs(tab.evaluate(where)[0]), .2)
            browser.close()


if __name__ == "__main__":
    unittest.main()
