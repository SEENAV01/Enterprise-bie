"""What is written on a board in the picture is written there (bie/brain/takhta.py): our own grain chain, on a village teacher's board."""
import unittest
from copy import deepcopy

from bie.brain import dhaara_parchi as dp
from bie.brain import takhta as tk
from tests.test_ghatna import BEEJ

SLIP = {**deepcopy(BEEJ), "schema": dp.SCHEMA, "point": "p1", "naam": "Beej ka chakkar"}
SLIP["cheez"]["beej"]["naam"], SLIP["cheez"]["daana"]["naam"] = "beej", "daana"
LINES = ["Beej khet mein jaata hai.", "Guruji ne kadam dar kadam poora raasta likh daala.", "Ab board par ek phool banta hai."]
PAL = {"2": [{"shabd": "kadam dar kadam", "dikhe": "board par cheezein ek-ek karke likhi jaayein"}], "3": [{"shabd": "phool", "dikhe": "board par phool bane"}]}
MAPS = {"worlds": {"Paathshala": {"at": {"board ka baayan": [30, 30], "board ka daayan": [70, 30], "guruji": [15, 50]}}, "Khet": {"at": {"mitti": [50, 70]}}}}


def film(place="Paathshala", **more):
    return {"shots": [{"id": "S1", "place": place, "sentences": [{"roman": x, "sketch": [{"id": "raah2", "kind": "line", "style": "road", "points": [[1, 1], [2, 2]]}] if i == 1 else []} for i, x in enumerate(LINES)], **more}]}


def plan(said=""):
    return {"khel": [{"parchi": SLIP}], "pal": PAL, "lines_md": said}


class OnTheBoard(unittest.TestCase):
    def test_the_heading_own_way_and_only_where_the_form_says_so(self):
        f = film()
        got = tk.likho(f, plan("== pehle\n1. Daana khalihan mein aata hai.\n== yeh\n1. Beej khet mein jaata hai.\n"), MAPS, {})
        self.assertEqual([(x["line"], x["names"]) for x in got], [(2, ["beej", "daana"])])
        first, second, third = (s.get("sketch") or [] for s in f["shots"][0]["sentences"])
        self.assertEqual((first, third), ([], []))                                       # a flower on the board is no way
        self.assertEqual({x["style"] for x in second}, {"chalk"})                        # and the line that ran from the teacher to nowhere is gone
        self.assertEqual([x["kind"] for x in second], ["text", "arrow", "text", "arrow"])
        words = [w.lower() for w in LINES[1].rstrip(".").split()]
        said = [words.index(x["on"].lower()) for x in second]
        self.assertEqual((said, said[0]), (sorted(said), words.index("kadam")))          # one after another, from the word that tells of it

    def test_what_the_voice_has_not_named_has_no_name_there(self):
        self.assertEqual(tk.naam_do([["beej"], ["daana", "anaaj"], ["G3", "ras"]], "beej se anaaj"), ["beej", "anaaj", tk.AAGE])
        f = film()
        self.assertEqual(tk.likho(f, plan(), MAPS, {}), [])                              # of two stops one has never been named: that is no way yet
        self.assertEqual(f["shots"][0]["sentences"][1]["sketch"][0]["id"], "raah2")

    def test_a_picture_without_a_board_and_a_living_world_keep_theirs(self):
        said = "Daana khalihan mein.\n" + LINES[0]
        self.assertEqual(tk.likho(film("Khet"), plan(said), MAPS, {}), [])
        self.assertEqual(tk.likho(film(ghatna={"jod": {}}), plan(said), MAPS, {}), [])

    def test_the_board_is_its_outline_or_the_points_on_it(self):
        self.assertEqual(tk.jagah({"areas": {"Blackboard": {"poly": [[20, 10], [80, 10], [80, 60], [20, 60]]}}}), [27.2, 16.0, 72.8, 54.0])
        self.assertEqual(tk.jagah(MAPS["worlds"]["Paathshala"]), [30.0, 17.0, 70.0, 37.0])
        self.assertIsNone(tk.jagah(MAPS["worlds"]["Khet"]))

    def test_an_arrow_keeps_clear_of_the_names(self):
        names, box = ["ek", "ek lamba naam yahan", "teen"], [25, 15, 75, 45]
        at, teer = tk.rachna(names, box, True)
        self.assertEqual(len(teer), 3)
        self.assertAlmostEqual(at[1][0], 50)                                             # the long one where there is room for it
        for (a, b), (i, j) in zip(teer, ((0, 1), (1, 2), (2, 0))):
            for p, k in ((a, i), (b, j)):
                self.assertFalse(abs(p[0] - at[k][0]) < .62 * len(names[k]) + 1.1 and abs(p[1] - at[k][1]) < 3.3, (names[k], p, at[k]))
        self.assertEqual(len(tk.rachna(["a", "b", "c"], box, False)[1]), 2)              # a way that does not come back has one arrow fewer


if __name__ == "__main__":
    unittest.main()
