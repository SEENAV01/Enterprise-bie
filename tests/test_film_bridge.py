"""The bridge: BIE's own toolbox blocks inside a film (Raasta 2a, 9 December 2026; ``bie/brain/film_bridge.py``)."""
import hashlib
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

sys.path.insert(0, str(ROOT / "tests"))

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


class TheGraphsFromCode(unittest.TestCase):
    """Part 2: a graph line's numbers come from graph_data's models of the book's figures, drawn through the bridge."""

    def test_the_spectra_peak_where_the_pigments_absorb_and_dip_in_the_green(self):
        from bie.brain import graph_data
        s = {x["label"]: x for x in graph_data.spectra()["data"]["series"]}
        a = s["chlorophyll a"]
        peak_blue = max(range(len(a["x"])), key=lambda i: a["y"][i] if a["x"][i] < 500 else -1)
        peak_red = max(range(len(a["x"])), key=lambda i: a["y"][i] if a["x"][i] > 600 else -1)
        self.assertAlmostEqual(a["x"][peak_blue], 430, delta=5)
        self.assertAlmostEqual(a["x"][peak_red], 662, delta=5)
        act = s["action spectrum"]
        green = act["y"][act["x"].index(550)]
        self.assertLess(green, 0.5 * max(act["y"]))                      # the gap in the green
        self.assertGreater(green, 0)                                     # but not nothing (accessory pigments)
        for line in s.values():
            self.assertLessEqual(max(line["y"]), 1.0)                    # absorbance drawn on one 0-1 scale

    def test_light_rises_then_levels_and_c4_saturates_before_c3(self):
        from bie.brain import graph_data
        lc = graph_data.light_curve()["data"]
        y = lc["y"]
        self.assertTrue(all(b >= a for a, b in zip(y, y[1:])))
        self.assertGreater(y[lc["x"].index(20)], 0.85 * max(y))           # mostly levelled by a fifth of full sun
        co2 = {x["label"]: x for x in graph_data.co2_curve()["data"]["series"]}
        c4, c3 = co2["C4"], co2["C3"]
        self.assertGreater(c4["y"][c4["x"].index(360)], 0.85 * max(c4["y"]))
        self.assertGreater(c3["y"][c3["x"].index(800)], c3["y"][c3["x"].index(460)] * 1.1)   # C3 still rising past 450

    def test_a_graph_line_gets_its_block_once_per_shot_and_an_unfitted_one_is_a_gap(self):
        from test_chhaya_film import written
        rows = [{"n": 1, "duniya": "Patta", "shape": "graph", "dekhna": "graph: roshni badhe to rate badhe, phir sapaat"},
                {"n": 2, "duniya": "Patta", "shape": "graph", "dekhna": "curve sapaat ho jaaye"},
                {"n": 3, "duniya": "Patta", "shape": "graph", "dekhna": "graph: paise aur samay"}]
        s, report = written(rows, {"Patta": {"at": {}}}, texts={1: "Roshni badhne par rate badhta hai.", 2: "Phir woh ruk jaata hai.",
                                                               3: "Yeh graph alag hai."})
        self.assertEqual(s[0]["block"]["name"], "function_graph")
        self.assertEqual(film_bridge.problems({"shots": [{"id": "S1", "sentences": [s[0]]}]}), [])
        self.assertNotIn("block", s[1])                                  # the shot's graph stays up
        self.assertTrue(any("no curve in graph_data fits" in g for g in report["gaps"]), report["gaps"])
        self.assertIn("NCERT", s[0]["block"]["source"])                  # where the numbers come from, in the records


if __name__ == "__main__":
    unittest.main()
