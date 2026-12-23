"""A diagram's names stand in its own boxes (bie/brain/naqsha.py, rule N5), in any subject: the boxes come from the
picture's map, which picture is a diagram from its own prompt."""
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tools"), str(ROOT / "tests")):
    if p not in sys.path:
        sys.path.insert(0, p)

from bie.brain import naqsha, studio_film  # noqa: E402

PROMPT = "16:9 clean flat 2D scientific flowchart on a plain background. Every box is BLANK inside."


def area(x0, y0, x1, y1):
    return {"box": [x0, y0, x1, y1], "poly": [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]}


# an economics chart: nothing here is biology
WORLD = {"at": {"Income (upar)": [50, 11], "Consumption": [30, 31], "Savings and loans": [70, 31], "'Investment' ka dabba": [70, 51],
                "Gross domestic product = GDP": [50, 71], "GDP": [50, 71], "sikka": [45, 11], "line": [[1, 1], [2, 2]]},
         "areas": {"Income (upar)": area(40, 8, 60, 14), "Consumption": area(20, 28, 40, 34), "Savings and loans": area(60, 28, 80, 34),
                   "'Investment' ka dabba": area(60, 48, 80, 54), "Gross domestic product = GDP": area(43, 68, 57, 74),
                   "GDP": area(43, 68, 57, 74), "sikka": area(42, 9, 47, 13)}}


def shot(*lines, prompt=PROMPT, **more):
    rows = [dict({"roman": t, "pins": [], "sketch": [], "words": [], "moves": [], "reacts": [], "unsketch": []}, **x) for t, x in lines]
    return dict({"id": "S1", "place": "Chart", "visual": {"image_prompt": prompt}, "sentences": rows}, **more)


def boxed(s):
    return [p["label"] for p in s["pins"] if p.get("boxed")]


class Names(unittest.TestCase):
    def write(self, *shots, world=WORLD):
        naqsha.write_names(list(shots), lambda s: world)
        return [s for x in shots for s in x["sentences"]]

    def test_each_name_stands_in_its_own_box_as_it_is_said_and_only_once(self):
        a, b = self.write(shot(("Sabse upar income hai.", {}), ("Income ka ek hissa consumption hai.", {})))
        self.assertEqual((boxed(a), boxed(b)), (["Income"], ["Consumption"]))
        pin = a["pins"][0]
        self.assertTrue(40 <= pin["x"] <= 60 and 8 <= pin["y"] <= 14)
        self.assertLessEqual(naqsha.CHAR * len("Income") * pin["boxed"], 20)

    def test_a_later_shot_of_the_same_diagram_starts_with_its_names(self):
        first, later = shot(("Sabse upar income hai.", {})), dict(shot(("Phir consumption hai.", {})), id="S2")
        a, b = self.write(first, later)
        self.assertEqual([(p["label"], bool(p.get("kept"))) for p in b["pins"]], [("Income", True), ("Consumption", False)])

    def test_the_arrow_that_carried_the_name_goes_and_the_box_lights(self):
        s, after = self.write(shot(
            ("Neeche investment hai.", {"sketch": [{"id": "teer1", "kind": "arrow", "points": [[80, 60], [70, 51]]},
                                                   {"id": "teer1", "kind": "text", "text": "Investment", "points": [[80, 62]]}]}),
            ("Ab aage chalo.", {"unsketch": [{"id": "teer1", "how": "fade"}]})))
        self.assertEqual(boxed(s), ["Investment"])
        self.assertEqual([x["kind"] for x in s["sketch"]], ["area"])
        self.assertEqual([u["id"] for u in after["unsketch"]], [s["sketch"][0]["id"]])     # not the arrow that is gone; the light

    def test_a_name_too_long_for_its_box_keeps_the_short_one_and_passes_beside_it(self):
        s, = self.write(shot(("Aakhir mein Gross domestic product hai, chhote mein GDP.",
                              {"pins": [{"label": "Gross domestic product = GDP", "x": 50, "y": 71}]})))
        self.assertEqual(boxed(s), ["GDP"])
        self.assertEqual([(p["label"], p["passing"]) for p in s["pins"] if p.get("passing")], [("Gross domestic product = GDP", True)])

    def test_two_boxes_named_together_each_get_their_own(self):
        world = copy.deepcopy(WORLD)
        world["at"].update({"Savings": [65, 31], "Loans": [75, 31]})
        world["areas"].update({"Savings": area(60, 28, 69.5, 34), "Loans": area(70.5, 28, 80, 34)})
        del world["at"]["Savings and loans"], world["areas"]["Savings and loans"]
        s, = self.write(shot(("Phir savings aur loans hain.", {"pins": [{"label": "Savings and loans", "x": 70, "y": 31}]})), world=world)
        self.assertEqual(sorted(boxed(s)), ["Savings", "loans"])

    def test_a_number_inside_a_name_does_not_cut_it(self):
        world = {"at": {"Fructose 1, 6-bisphosphate": [50, 31]}, "areas": {"Fructose 1, 6-bisphosphate": area(38, 28, 62, 34)}}
        s, = self.write(shot(("Ab fructose 1, 6-bisphosphate bana.", {"pins": [{"label": "fructose 1, 6-bisphosphate", "x": 50, "y": 31}]})), world=world)
        self.assertEqual(boxed(s), ["fructose 1, 6-bisphosphate"])

    def test_a_little_picture_inside_a_box_is_not_a_box(self):
        self.assertNotIn("sikka", [n for b in naqsha.boxes(WORLD) for n in b["names"]])

    def test_a_scene_is_left_as_it_is(self):
        before = shot(("Sabse upar income hai.", {"pins": [{"label": "Income", "x": 50, "y": 11}]}), prompt="photoreal market street")
        after = copy.deepcopy(before)
        self.write(after)
        self.assertEqual(before, after)

    def test_a_molecule_never_covers_a_name(self):
        world = {"at": {"Glucose": [50, 11], "Pyruvate": [50, 71]}, "areas": {"Glucose": area(40, 8, 60, 14), "Pyruvate": area(40, 68, 60, 74)}}
        s, = self.write(shot(("Glucose se pyruvate banta hai.", {"moves": [
            {"what": "glucose", "points": [[49, 12], [50, 11]], "count": 1, "size": 2.0},
            {"what": "glucose", "points": [[50, 11], [50, 71]], "count": 1, "size": 2.0}]})), world=world)
        self.assertEqual(len(s["moves"]), 1)                                     # the one that only stood on its box is gone
        from bie.brain.chhaya_film import body
        self.assertLessEqual(body("glucose")[0] * s["moves"][0]["size"], naqsha.SMALL + 0.1)

    def test_notes_and_counts_stand_on_empty_ground(self):
        s, = self.write(shot(("Income ke beech ke kai kadam chhupe hain.", {
            "sketch": [{"id": "t", "kind": "text", "text": "kai kadam chhupe", "points": [[50, 11]]}],
            "words": [{"text": "rupaye", "do": "count", "x": 50, "y": 12}],
            "count": {"x": 50, "y": 12, "groups": [{"n": 2, "label": "rupaye"}]}})))
        spots = [s["sketch"][0]["points"][0], [s["words"][0]["x"], s["words"][0]["y"]], [s["count"]["x"], s["count"]["y"]]]
        for x, y in spots:
            self.assertFalse(any(b["box"][0] - 2 < x < b["box"][2] + 2 and b["box"][1] - 2 < y < b["box"][3] + 2 for b in naqsha.boxes(WORLD)), (x, y))
        self.assertEqual(len({tuple(p) for p in spots}), 3)

    def test_what_breaks_goes_to_the_boxes_that_name_it(self):
        world = {"at": {"Fructose": [50, 11], "Glucose": [30, 51], "Pyruvate": [70, 51]},
                 "areas": {"Fructose": area(40, 8, 60, 14), "Glucose": area(20, 48, 40, 54), "Pyruvate": area(60, 48, 80, 54)}}
        s, = self.write(shot(("Yeh toot jaata hai.", {"reacts": [{"at": [50, 30], "size": 1.8, "inputs": [{"what": "glucose", "from": [9, 9]}],
                              "outputs": [{"what": "pyruvate", "to": [50, 11]}, {"what": "pyruvate", "to": [50, 20]}]}]})), world=world)
        r = s["reacts"][0]
        self.assertEqual((r["inputs"][0]["from"], [(x["what"], x["n"], x["to"]) for x in r["outputs"]]), ([30, 57.5], [("pyruvate", 2, [70, 57.5])]))

    def test_the_page_and_the_checks_know_a_boxed_name(self):
        pin = studio_film.word_times({"pins": [{"label": "GDP", "x": 50, "y": 71, "boxed": 1.6}]}, "Ab GDP dekho.", 4.0)["pins"][0]
        self.assertEqual(pin["bx"], 1.6)
        page = (ROOT / "bie/brain/studio_player.html").read_text(encoding="utf-8")
        self.assertIn(".pin.boxed{", page)
        self.assertIn("boxed:p.bx", page)


class Models(unittest.TestCase):
    def test_a_drawing_of_a_process_is_not_a_view_of_a_cell(self):
        for prompt in (PROMPT, "the respiratory pathway built as a staircase", "photoreal scientific illustration at molecular scale"):
            self.assertTrue(studio_film.drawn_model(prompt), prompt)
        self.assertFalse(studio_film.drawn_model("photoreal cutaway of a whole leaf in sunlight"))

    def test_a_look_that_is_ruled_out_is_not_asked_for(self):
        import film_check
        self.assertIsNone(film_check.toy_look("matte textures (nothing glossy or plastic), seen from the front"))
        self.assertIsNotNone(film_check.toy_look("proteins like a museum model"))


if __name__ == "__main__":
    unittest.main()
