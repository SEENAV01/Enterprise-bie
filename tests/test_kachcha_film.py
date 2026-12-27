"""The raw film: measuring lines as code wrote them, played from the form before a film is made (promised 27 December 2026)."""
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import kachcha_film  # noqa: E402

from bie.brain import soch_karo  # noqa: E402
from tests.test_soch_karo import MODEL, THINGS, W, pal  # noqa: E402

LINES = ["Yeh chord AB hai", "Ab isse camera se dekho", "Yeh sadak ki baat hai"]


def run():
    form = {"kiska": {"Curve": "gaadi", "Chord AB": "gaadi"}, "saamaan": {W: THINGS}, "lines": [
        {"n": 1, "pal": [pal("chord AB", "Chord AB", "dikhna", "bade shabd CHORD")], "maan": []}, {"n": 2, "pal": [pal("camera", "Camera")], "maan": []}]}
    tags = {"duniya": [{"naam": W, "scale": "abstract"}], "lines": [{"n": 1, "duniya": W}, {"n": 2, "duniya": W}, {"n": 3, "duniya": "Sadak"}]}
    return tags, soch_karo.likho(form, tags, LINES, MODEL)


class KachchaFilm(unittest.TestCase):
    def test_only_measuring_lines_with_their_words_and_what_is_left(self):
        tags, got = run()
        film = kachcha_film.scenes("h2-2x", "2.2x", LINES, tags, got)
        self.assertEqual([(l["n"], bool(l["why"])) for l in film["lines"]], [(1, False), (2, True)])        # the road's line is not its own
        first = film["lines"][0]
        self.assertIn({"thing": "Chord AB", "maan": {"dikhe": 1}, "at": kachcha_film.when(LINES[0], "chord AB")}, first["badlo"])
        self.assertEqual([(m["kind"], m.get("words")) for m in first["nishaan"]], [("bada", "CHORD")])
        self.assertGreater(kachcha_film.when(LINES[0], "chord AB"), 0.2)

    def test_the_page_draws_with_the_players_own_code_and_fetches_nothing(self):
        tags, got = run()
        page = kachcha_film.page([kachcha_film.scenes("h2-2x", "2.2x", LINES, tags, got)])
        self.assertIn(kachcha_film.player_code(), page)
        self.assertIn("function thDraw(", page)
        outside = [u for u in re.findall(r"https?://[^\s\"'<)]+", page) if not u.startswith("http://www.w3.org/")]
        self.assertEqual((outside, "@@" in page), ([], False))

    def test_a_runs_folder_makes_the_page(self):
        tags, got = run()
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "chhaya.json").write_text(json.dumps({"films": {"h2-2x": {"title": "Chord", "lines": LINES, "tags": tags}}}), encoding="utf-8")
            Path(tmp, "soch-karo.json").write_text(json.dumps({"films": {"h2-2x": got}}), encoding="utf-8")      # keys come back as strings
            out = Path(tmp, "k.html")
            self.assertEqual(kachcha_film.main(["--run", tmp, "--out", str(out)]), 0)
            page = out.read_text(encoding="utf-8")
            self.assertIn('"title": "2.2x"', page)       # each part by its number: a heading's parts share one title
            self.assertEqual(kachcha_film.films_of({"h2-2x": {"lines": LINES, "tags": tags}}, {"h2-2x": got, "h2-2y": {}})[0]["film"], "h2-2x")


if __name__ == "__main__":
    unittest.main()
