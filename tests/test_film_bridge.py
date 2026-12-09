"""The bridge: BIE's own toolbox blocks inside a film (Raasta 2a, 9 December 2026; ``bie/brain/film_bridge.py``)."""
import hashlib
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import film_almaari, film_bridge, studio_film  # noqa: E402

GRAPH = {"name": "function_graph", "data": {"x": [0, 100, 200], "y": [-3, 12, 18], "title": "Light curve"},
         "box": [18, 10, 82, 70], "on": "light"}


def film(block):
    return {"shots": [{"id": "S1", "sentences": [{"roman": "Light badhne par rate badhta hai.", "block": block}]}]}


class TheBundle(unittest.TestCase):
    def test_the_bundle_is_built_from_todays_sources(self):
        entry = film_bridge.ledger_entry()
        self.assertEqual(entry["file"], "bie-bridge.js")
        self.assertEqual(entry["sha256"], hashlib.sha256(film_bridge.BUNDLE.read_bytes()).hexdigest())
        # a change to a block or the bundle's entry means: build again (python -m bie.brain.film_bridge)
        self.assertEqual(entry["sources_sha256"], film_bridge.sources_sha256())
        self.assertEqual(set(entry["packages"]), set(film_bridge.PACKAGES))

    def test_the_registry_and_the_bundle_name_the_same_blocks(self):
        entry = (film_bridge.PREVIEW / "main-bridge.tsx").read_text(encoding="utf-8")
        names = re.findall(r'"([a-z_0-9]+)"', entry[entry.index("export const NAMES"):entry.index("];")])
        self.assertEqual(sorted(names), sorted(film_bridge.BLOCKS))
        bundle = film_bridge.BUNDLE.read_text(encoding="utf-8")
        for name in film_bridge.BLOCKS:
            self.assertIn(f'"{name}"', bundle)
        self.assertIn("BIEBlocks", bundle)

    def test_licences_are_kept_beside_it(self):
        text = (film_bridge.ALMAARI / "LICENSE-bridge.txt").read_text(encoding="utf-8")
        for name in ("react", "d3", "katex"):
            self.assertIn(f"==== {name} ====", text)


class TheChecks(unittest.TestCase):
    def test_a_good_block_passes(self):
        self.assertEqual(film_bridge.problems(film(GRAPH)), [])

    def test_a_block_the_bridge_cannot_draw_or_without_its_data_is_named(self):
        self.assertIn("not one the film's bridge can draw", film_bridge.problems(film(dict(GRAPH, name="pie3d")))[0])
        self.assertIn("lacks y", film_bridge.problems(film(dict(GRAPH, data={"x": [1, 2]})))[0])
        self.assertIn("has no data", film_bridge.problems(film(dict(GRAPH, data=None)))[0])

    def test_a_panel_stays_above_the_subtitles_and_big_enough(self):
        self.assertIn("above the subtitles", film_bridge.problems(film(dict(GRAPH, box=[10, 40, 90, 95])))[0])
        self.assertIn("too small", film_bridge.problems(film(dict(GRAPH, box=[10, 10, 30, 30])))[0])

    def test_the_film_checks_include_the_blocks(self):
        bad = film(dict(GRAPH, name="pie3d"))
        bad.update(title="t", look="a look of at least twenty characters")
        self.assertTrue(any("bridge can draw" in p for p in studio_film.problems(bad, {"script_lines": ["x"]})))


class ThePage(unittest.TestCase):
    def test_the_page_carries_the_bundle_only_when_a_block_is_drawn(self):
        page = "<script>/*__BIE_LIBS__*/</script>"
        mark = film_almaari.LIB_MARK
        page = page.replace("/*__BIE_LIBS__*/", mark)
        with_block = film_almaari.with_libs(page, film(GRAPH))
        without = film_almaari.with_libs(page, film(None))
        self.assertIn("BIEBlocks", with_block)
        self.assertNotIn("BIEBlocks", without)
        self.assertNotIn("</script", with_block[len("<script>"):-len("</script>")])

    def test_the_player_opens_the_panel_on_its_word_and_runs_it_with_the_film(self):
        page = (ROOT / "bie" / "brain" / "studio_player.html").read_text(encoding="utf-8")
        self.assertIn("if(t.block)later(t.block.at||0,()=>blockDo(t.block));", page)
        self.assertIn("blockGone();", page[page.index("function sideLayers("):page.index("function sideLayers(") + 200])
        self.assertIn("if(BLK)BLK.h.seek((now-BLK.t0)/1000);", page)
        do = page[page.index("function blockDo("):page.index("function showTable(")]
        self.assertIn("window.BIEBlocks.mount(inner,b.name,b.data||{},{fps:30})", do)

    def test_player_data_carries_the_block_with_its_word_time(self):
        data = studio_film.player_data(film(GRAPH), images={}, audio={("S1", 0): {"dur": 4.0, "uri": ""}},
                                       chapter="c", question={})
        block = data["shots"][0]["sentences"][0]["block"]
        self.assertEqual(block["name"], "function_graph")
        self.assertEqual(block["box"], [18.0, 10.0, 82.0, 70.0])
        self.assertGreater(block["at"], 0)                     # "light" is the line's second word


if __name__ == "__main__":
    unittest.main()
